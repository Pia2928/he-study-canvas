import csv, io, json, os, tempfile
os.environ["DB_PATH"] = os.path.join(tempfile.mkdtemp(), "t.db")
os.environ["ADMIN_TOKEN"] = "tok"
os.environ["ALLOW_FORCED_CONDITION"] = "1"
os.environ["ALLOW_PREVIEW_PID"] = "1"
os.environ["SURVEY_URL"] = "https://example.qualtrics.com/jfe/form/SV_x"
for k in ("ANTHROPIC_API_KEY", "OPENAI_API_KEY", "AZURE_OPENAI_API_KEY"):
    os.environ.pop(k, None)
import app as study, content, randomisation

c = study.app.test_client()


OWN_IDEA = "Mobile bike repairs for commuters in my neighbourhood"


def start(pid, cond=None, idea=True):
    q = f"/study?pid={pid}" + (f"&cond={cond}" if cond else "")
    r = c.get(q)
    assert r.status_code == 302 and "/intro" in r.headers["Location"], r.status_code
    if idea:                                  # the participant enters an idea of their own on the start page
        assert c.post("/api/idea", json={"pid": pid, "text": OWN_IDEA}).get_json()["ok"]
    return r


def test_balance_and_same_ideas():
    for i in range(16):
        start(f"P{i:03d}")
    with study.app.app_context():
        rows = study.get_db().execute("SELECT condition, COUNT(*) n FROM participants GROUP BY condition").fetchall()
    counts = {r["condition"]: r["n"] for r in rows}
    assert counts == {"canvas_ai": 8, "canvas_noai": 8}, counts
    # intro page: no example ideas, the same for both conditions; the participant writes their own
    pages = {}
    for pid, cond in (("A1", "canvas_ai"), ("N1", "canvas_noai")):
        start(pid, cond, idea=False)
        pages[cond] = c.get(f"/intro?pid={pid}").get_data(as_text=True)
    for cond, page in pages.items():
        assert 'id="ownidea"' in page                    # participants bring an idea of their own
        for i in content.IDEAS:
            assert i["name"] not in page                 # no example ideas are shown
    assert "AI co-creator" in pages["canvas_ai"] and "Compi" not in pages["canvas_ai"] and "AI co-creator" not in pages["canvas_noai"]


def test_canvas_pages():
    start("A2", "canvas_ai"); start("N2", "canvas_noai")
    ai, noai = (c.get(f"/canvas?pid={p}").get_data(as_text=True) for p in ("A2", "N2"))
    assert 'id="chatform"' in ai and "Your AI co-creator tells you straight" in ai
    assert 'id="chatform"' not in noai and "AI co-creator" not in noai and " AI " not in noai and "AI " not in noai.split("<script")[0].replace("MAIN", "")
    assert 'id="guide-tips"' in noai and 'id="guide-tips"' in ai and 'id="thread"' in ai and 'id="thread"' not in noai
    for b in content.BLOCKS:
        assert b["title"] in ai and b["title"] in noai
    assert c.post("/api/chat", json={"pid": "N2", "message": "hi"}).status_code == 403
    assert c.post("/api/suggest", json={"pid": "N2", "box": "customers"}).status_code == 403


def test_save_submit_and_exports():
    start("S1", "canvas_ai"); c.get("/canvas?pid=S1")
    boxes = {"title": "Tail Waggers", "tagline": "Walks you can trust", "theme": "teal",
             **{k: f"text for {k}" for k in content.BLOCK_KEYS}}
    assert c.post("/api/canvas", json={"pid": "S1", "boxes": boxes}).status_code == 200
    boxes["uvp"] = "changed uvp"
    c.post("/api/canvas", json={"pid": "S1", "boxes": boxes})
    # too few boxes
    start("S2", "canvas_noai"); c.get("/canvas?pid=S2")
    r = c.post("/api/canvas/submit", json={"pid": "S2", "boxes": {"title": "x", "uvp": "a"}, "how": "button"})
    assert r.status_code == 400
    # timeout hands in whatever is there, flagged incomplete
    r = c.post("/api/canvas/submit", json={"pid": "S2", "boxes": {"title": "x", "uvp": "a"}, "how": "timeout"})
    assert r.status_code == 200
    r = c.post("/api/canvas/submit", json={"pid": "S1", "boxes": boxes, "how": "button"})
    assert r.status_code == 200
    assert c.get("/canvas?pid=S1").status_code == 302          # already handed in -> done
    assert c.post("/api/canvas", json={"pid": "S1", "boxes": {"title": "late"}}).get_json()["submitted"]
    assert c.get("/canvas?pid=S1").status_code == 302                         # after hand-in the normal page goes to the survey
    if study.MACHINE or study.PITCH:                                           # "Keep working": the same plan in a second tab, no time limit, nothing more is saved
        assert "late: true" in c.get("/canvas?pid=S1&late=1").get_data(as_text=True)
    done = c.get("/done?pid=S1").get_data(as_text=True)
    assert "SV_x?pid=S1&amp;cond=canvas_ai" in done or "SV_x?pid=S1&cond=canvas_ai" in done   # pid and condition both go to Qualtrics
    def exp(name, token="tok"):
        return c.get(f"/admin/export/{name}.csv?token={token}")
    assert exp("canvases", "bad").status_code == 403
    rows = list(csv.DictReader(io.StringIO(exp("canvases").get_data(as_text=True))))
    s1 = [r for r in rows if r["pid"] == "S1"][0]
    assert s1["tagline"] == "Walks you can trust" and s1["theme"] == "teal"
    assert s1["title"] == "Tail Waggers" and s1["uvp"] == "changed uvp" and s1["complete"] == "1"
    s2 = [r for r in rows if r["pid"] == "S2"][0]
    assert s2["complete"] == "0" and s2["how_submitted"] == "timeout"
    assert s1["n_empty"] == "0" and s1["n_filled"] == str(len(content.BLOCK_KEYS))
    assert s2["n_empty"] == str(len(content.BLOCK_KEYS) - 1)                  # exclusion rule: more than four of nine empty
    c.post("/api/canvas/submit", json={"pid": "S2", "boxes": {"title": "x", "uvp": "a"}, "how": "timeout"})
    assert "cond=canvas_noai" in c.get("/done?pid=S2").get_data(as_text=True).replace("&amp;", "&")
    log = list(csv.DictReader(io.StringIO(exp("canvas_log").get_data(as_text=True))))
    assert [r["text"] for r in log if r["pid"] == "S1" and r["box"] == "uvp"] == ["text for uvp", "changed uvp"]
    summ = list(csv.DictReader(io.StringIO(exp("summary").get_data(as_text=True))))
    assert {"n_user_messages", "prompt_words_total", "n_edits"} <= set(summ[0])
    assert "Tail Waggers" in c.get("/admin/slide/S1?token=tok").get_data(as_text=True)


def test_ai_suggest_and_chat_mock():
    start("C1", "canvas_ai"); c.get("/canvas?pid=C1")
    r = c.post("/api/suggest", json={"pid": "C1", "box": "customers", "boxes": {}})
    j = r.get_json()
    assert r.status_code == 200 and j["reply"] and len(j["suggestions"]) == 3
    again = c.post("/api/suggest", json={"pid": "C1", "box": "customers", "boxes": {}}).get_json()
    assert again.get("cached") and again["suggestions"] == j["suggestions"]       # asked only once per box
    assert c.post("/api/suggest", json={"pid": "C1", "box": "nonsense"}).status_code == 400
    for i in range(3):      # coming back to a changed box gives a fresh reaction, at most three times
        r2 = c.post("/api/suggest", json={"pid": "C1", "box": "customers", "refresh": True, "boxes": {"customers": f"v{i}"}})
        assert r2.status_code == 200 and not r2.get_json().get("cached")
    assert c.post("/api/suggest", json={"pid": "C1", "box": "customers", "refresh": True}).status_code == 429
    r = c.post("/api/chat", json={"pid": "C1", "message": "Who are my customers?", "box": "customers",
                                  "boxes": {"customers": "students"}})
    assert r.status_code == 200 and r.get_json()["reply"]
    c.post("/api/chat", json={"pid": "C1", "message": "More suggestions", "box": "customers", "quick": "more"})
    with study.app.app_context():
        rows = study.get_db().execute("SELECT role, kind, box FROM messages WHERE pid = 'C1' ORDER BY id").fetchall()
    assert [(m["role"], m["kind"]) for m in rows] == [("assistant", "greeting"), ("assistant", "auto"),
                                                      ("assistant", "reopen"), ("assistant", "reopen"), ("assistant", "reopen"),
                                                      ("user", "reply"),
                                                      ("assistant", "reply"), ("user", "quick"), ("assistant", "reply")]
    summ = {r["pid"]: r for r in csv.DictReader(io.StringIO(
        c.get("/admin/export/summary.csv?token=tok").get_data(as_text=True)))}["C1"]
    assert summ["n_user_messages"] == "1" and summ["n_quick_buttons"] == "1" and summ["n_suggestion_sets"] == "1"
    import prompts
    p = prompts.system_prompt(content.IDEAS[2], {"customers": "students", "title": "Resale"}, "customers", "open")
    assert "Reselling" in p and "students" in p and "JSON" in p
    assert prompts.parse_reply('{"reply": "Hi", "suggestions": ["a", "b", "c", "d"]}') == ("Hi", ["a", "b", "c"])
    assert prompts.parse_reply("plain text *here*") == ("plain text here", [])
    # leaks seen in the pilot: the answer written twice (plain text, then JSON), JSON cut off, code fences, corrections
    twice = 'Pick one group. Which?\n\n{"reply": "Pick one group. Which?", "suggestions": ["Students", "Commuters"]}'
    assert prompts.parse_reply(twice) == ("Pick one group. Which?", ["Students", "Commuters"])
    cut = 'Pick one group. Which?\n\n{"reply": "Pick one group. Which?", "suggestions": ["Students", "Commu'
    assert prompts.parse_reply(cut) == ("Pick one group. Which?", ["Students"])
    assert prompts.parse_reply('{"reply": "Short one. And a cut off sen')[0] == "Short one."
    assert prompts.parse_reply('```json\n{"reply": "Fenced", "suggestions": ["a"]}\n```') == ("Fenced", ["a"])
    assert prompts.parse_reply('{"reply": "First", "suggestions": []} wait {"reply": "Second", "suggestions": ["b"]}') == ("Second", ["b"])
    for raw in (twice, cut, '{"reply": "Cut off reply that never clo'):
        assert "{" not in prompts.parse_reply(raw)[0] and '"reply"' not in prompts.parse_reply(raw)[0]


def test_done_requires_handing_in_and_csv_is_safe():
    start("D1", "canvas_noai"); c.get("/canvas?pid=D1")
    assert c.get("/done?pid=D1").status_code == 302 and "/canvas" in c.get("/done?pid=D1").headers["Location"]
    boxes = {"title": "=HYPERLINK(\"http://x\")", **{k: "ok words here" for k in content.BLOCK_KEYS}}
    c.post("/api/canvas/submit", json={"pid": "D1", "boxes": boxes, "how": "button"})
    assert c.get("/done?pid=D1").status_code == 200
    rows = list(csv.DictReader(io.StringIO(c.get("/admin/export/canvases.csv?token=tok").get_data(as_text=True))))
    assert [r for r in rows if r["pid"] == "D1"][0]["title"].startswith("'=")


def test_bad_input_is_handled():
    start("F1", "canvas_ai"); c.get("/canvas?pid=F1")
    assert c.post("/api/canvas", json={"pid": "F1", "boxes": "not a dict"}).status_code == 200
    assert c.post("/api/canvas", data="not json", content_type="text/plain").status_code == 404
    assert c.post("/api/canvas", json={"pid": "../etc", "boxes": {}}).status_code == 404
    assert c.post("/api/chat", json={"pid": "F1", "message": "   "}).status_code == 400
    assert c.post("/api/event", json={"pid": "F1", "events": [{"type": "BAD TYPE!"}, 5, {"type": "paste"}]}).status_code == 200
    big = c.post("/api/canvas", json={"pid": "F1", "boxes": {"customers": "x" * 100000}})
    assert big.status_code == 200
    with study.app.app_context():
        assert len(study.load_boxes(study.get_db(), "F1")["customers"]) == content.MAX_BOX_CHARS
    assert c.get("/study?pid=bad%20id").status_code == 400
    assert c.get("/admin/slide/NOBODY?token=tok").status_code == 404
    assert c.post("/api/canvas", json={"pid": "F1", "boxes": {"theme": "<script>"}}).status_code == 200
    with study.app.app_context():
        assert study.load_boxes(study.get_db(), "F1")["theme"] == content.THEME_KEYS[0]


def test_misc():
    assert c.get("/study").status_code == 302       # preview pid allowed in tests
    assert c.get("/intro?pid=NOPE").status_code == 302
    # the participant enters an idea of their own; it is stored, remembered and can change until a box is filled
    start("CH1", "canvas_ai", idea=False)
    assert "/intro" in c.get("/canvas?pid=CH1").headers["Location"]      # no idea yet: back to the start page
    assert c.post("/api/idea", json={"pid": "CH1", "text": "   "}).status_code == 400      # only an empty idea is refused
    assert c.post("/api/idea", json={"pid": "CH1", "text": "Dog walking"}).get_json()["ok"]      # no minimum word count
    assert c.post("/api/idea", json={"pid": "CH1", "idea": 5}).status_code == 400   # the examples cannot be chosen
    assert c.post("/api/idea", json={"pid": "CH1", "text": "  Pet   portraits\nfor dog owners "}).get_json()["ok"]
    assert "Pet portraits for dog owners" in c.get("/intro?pid=CH1").get_data(as_text=True)
    assert "Pet portraits for dog owners" in c.get("/canvas?pid=CH1").get_data(as_text=True)
    pl = c.get("/plan?pid=CH1")                                          # participants can download their own plan
    assert pl.status_code == 200 and "attachment" in pl.headers["Content-Disposition"]
    assert "Pet portraits for dog owners" in pl.get_data(as_text=True) and c.get("/plan?pid=NOPE").status_code == 404
    assert "Please write down a rough idea for a business you would like to develop" in c.get("/intro?pid=CH1").get_data(as_text=True)
    ip = c.get("/intro?pid=CH1").get_data(as_text=True)
    assert "Register" not in ip and "At a glance" not in ip and "placeholder=" not in ip
    assert "double the rate" not in ip and "The prize" not in ip
    assert "Open for business" not in ip and "Submit your project plan" in ip
    with study.app.app_context():
        row = study.participant(study.get_db(), "CH1")
        assert study.idea_of(row)["own"] and study.idea_of(row)["what"] == "Pet portraits for dog owners"
        import prompts
        sp = prompts.system_prompt(study.idea_of(row), {}, "customers", "open")
        assert "OWN idea" in sp and "Pet portraits for dog owners" in sp and "Reselling" not in sp
    c.post("/api/canvas", json={"pid": "CH1", "boxes": {"customers": "students nearby"}})
    assert c.post("/api/idea", json={"pid": "CH1", "text": "A completely different idea here"}).get_json()["ok"] is False
    assert c.get("/health").get_json()["status"] == "ok"
    assert c.get("/admin/try/ai").status_code == 403
    if study.ADMIN_TOKEN:
        r = c.get(f"/admin/try/noai?token={study.ADMIN_TOKEN}")
        assert r.status_code == 302 and "PREVIEW-NOAI-" in r.headers["Location"]
        r2 = c.get(f"/admin/try/noai?token={study.ADMIN_TOKEN}")
        assert r2.headers["Location"] != r.headers["Location"]
        assert c.get(f"/admin/try/zzz?token={study.ADMIN_TOKEN}").status_code == 404
    assert c.get("/admin/balance").status_code == 403


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
    print("All canvas tests passed.")


def test_parse_reply_never_shows_code():
    import prompts
    """Every odd shape the model has produced: the participant gets readable text or nothing (the caller asks again)."""
    ok = {
        "{'reply': 'Hi there.', 'suggestions': ['a b c']}": "Hi there.",
        '{"response": "Hi there.", "suggestions": ["a b c"]}': "Hi there.",
        '{"reply": "{\\"reply\\": \\"Inner.\\", \\"suggestions\\": []}", "suggestions": []}': "Inner.",
        '{reply: "Hi there.", suggestions: ["a b c"]}': "Hi there.",
        '<reply>Hi there.</reply><suggestions>["a"]</suggestions>': "Hi there.",
        '{"reply": "Try "dog walks" first.", "suggestions": ["a b c"]}': 'Try "dog walks" first.',
        'Sure!\n{"reply": "Hi.", "suggestions": []}': "Hi.",
        "[MOCK] fine": "[MOCK] fine",
    }
    for raw, want in ok.items():
        assert prompts.parse_reply(raw)[0] == want, raw
    for raw in ('["a b c", "d e f"]', '{"suggestions": ["a b c"]}', "{", '```json\n{"suggestions": []}\n```'):
        assert prompts.parse_reply(raw) == ("", []), raw


def test_old_leaky_rows_are_cleaned_on_the_way_out():
    assert study.tidy("Plain reply.", ["a"]) == ("Plain reply.", ["a"])
    assert study.tidy('{"reply": "Cleaned.", "suggestions": ["x y z"]}', []) == ("Cleaned.", ["x y z"])
    assert study.tidy("```json\n{'reply': 'Cleaned too.', 'suggestions': []}\n```", [])[0] == "Cleaned too."
    text, sugg = study.tidy('{"suggestions": ["a b c"]}', [])
    assert text == study.TEXTS["ai_error"] and not study.looks_like_code(text)


def test_free_continuation_after_hand_in():
    """After the hand-in the person can keep working with no time limit: the handed-in plan stays, the extended version is stored next to it."""
    start("FC1", "canvas_ai")
    c.get("/canvas?pid=FC1")
    boxes = {"title": "Bike", "tagline": "We fix", "theme": "indigo", **{k: "some words about this box here" for k in content.BLOCK_KEYS}}
    assert c.post("/api/canvas/submit", json={"pid": "FC1", "boxes": boxes, "how": "button"}).status_code == 200
    assert c.get("/canvas?pid=FC1").status_code == 302                                   # normal page after hand-in: go to the thank-you page
    done = c.get("/done?pid=FC1").get_data(as_text=True)
    assert "Keep working on my plan" in done and "late=1" in done and "Not filled in" not in done
    page = c.get("/canvas?pid=FC1&late=1")
    assert page.status_code == 200 and "late: true" in page.get_data(as_text=True)
    more = dict(boxes, uvp="a much longer value proposition added after the hand-in")
    assert c.post("/api/canvas", json={"pid": "FC1", "boxes": more, "late": True}).get_json()["submitted"]
    with study.app.app_context():
        db = study.get_db()
        assert json.loads(db.execute("SELECT boxes_json FROM canvas WHERE pid='FC1'").fetchone()[0])["uvp"] == "some words about this box here"   # handed-in plan unchanged
        assert "after the hand-in" in db.execute("SELECT boxes_json FROM late_canvas WHERE pid='FC1'").fetchone()[0]
        assert db.execute("SELECT COUNT(*) FROM canvas_log WHERE pid='FC1' AND box='late:uvp'").fetchone()[0] == 1
    assert "after the hand-in" in c.get("/canvas?pid=FC1&late=1").get_data(as_text=True)    # coming back shows the extended version


def test_automatic_instruction_counts_as_ai_interaction():
    start("AI9", "canvas_ai"); c.get("/canvas?pid=AI9")
    for key in ("customers", "uvp"):
        c.post("/api/event", json={"pid": "AI9", "page": "canvas", "type": "ai_instruction_shown", "detail": key})
    c.post("/api/event", json={"pid": "AI9", "page": "canvas", "type": "suggestion_used", "detail": "uvp"})
    boxes = {"title": "t", **{k: "ok words here" for k in content.BLOCK_KEYS}}
    c.post("/api/canvas/submit", json={"pid": "AI9", "boxes": boxes, "how": "button"})
    rows = list(csv.DictReader(io.StringIO(c.get("/admin/export/canvases.csv?token=tok").get_data(as_text=True))))
    r = [x for x in rows if x["pid"] == "AI9"][0]
    assert (r["n_ai_instructions"], r["n_ai_inserted"], r["n_ai_interactions"]) == ("2", "1", "3")


def test_own_ideas_get_profitable_opportunity_information():
    import prompts
    for text, key in (("Online maths tutoring for school pupils", "Tutoring and homework help"),
                      ("Etsy shop with personalised necklaces", "Etsy seller"), ("I want to be a dog walker in Leeds", "Dog walking and pet sitting"),
                      ("bjbkb", None)):
        idea = {"name": text, "what": text, "own": True}
        assert content.broad_idea_key(idea) == key
        sys_prompt = prompts.system_prompt(idea, {}, "customers", "open")
        assert ("INFORMATION ABOUT PROFITABLE OPPORTUNITIES" in sys_prompt) and (("- (none)" in sys_prompt) == (key is None))
