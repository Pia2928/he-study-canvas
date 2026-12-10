# content.py: everything participants read. Edit wording here, not in the code.

# The same five ideas for everyone: small side businesses that fit university students and people with a main job.
# Deliberately no money figures.
IDEAS = [
    {"name": "Dog walking and pet sitting", "what": "Walk dogs and look after pets for owners who are at work or away, in your neighborhood, around your own shifts or lectures."},
    {"name": "Odd jobs and furniture assembly", "what": "Help neighbors and busy people with furniture, hanging shelves, garden tidying and small repairs, booked by message."},
    {"name": "Reselling on eBay and Poshmark", "what": "Find second-hand clothes, sneakers or gadgets (thrift stores, flea markets, your own wardrobe) and resell them online at a profit."},
    {"name": "Online help for small businesses", "what": "Small businesses such as cafes, salons, tradespeople and online shops are too busy for office tasks. From home, in the hours you choose, you could answer their emails and messages, manage bookings, update spreadsheets or their online shop, or post on their Instagram and Facebook. You are paid per task or per hour."},
    {"name": "Tutoring and homework help", "what": "Help school students with homework, reading or math, or practise English with learners, online or at home, outside school hours."},
]
# One short line per idea, shown on the cards in "pitch" mode (UI_MODE=pitch).
for _i, _line in zip(IDEAS, ["Walk and look after pets while owners are at work.",
                             "Build furniture and fix small things for neighbors.",
                             "Buy second-hand, resell online for a profit.",
                             "Handle messages and bookings for local businesses.",
                             "Help students with homework and exams."]):
    _i["line"] = _line
# Information about profitable opportunities the AI co-creator may draw on. Deliberately NOT country-specific: no local statistics,
# currencies or rules. The AI uses the participant's own country, city and currency if they share them, and otherwise stays general.
IDEA_FACTS = {
    "Dog walking and pet sitting": [
        "Reasoning, not a statistic: owners with long or irregular working hours, and people in flats in big cities, need walkers most. Walking groups of dogs earns more per hour than single walks.",
        "Prices differ a lot by country and city: tell them to look at what local walkers or pet-care platforms charge before fixing a price."],
    "Odd jobs and furniture assembly": [
        "Reasoning, not a statistic: renters, new movers and busy people in big cities pay for assembly because they lack tools or time.",
        "Handymen usually charge a minimum call-out, so bundling several small jobs into one visit pays better than single small jobs."],
    "Reselling on eBay and Poshmark": [
        "Reasoning, not a statistic: big cities have more thrift stores, student areas and buyers who collect in person, so stock is easier to find and sell.",
        "Buying items to resell is more likely to count as trading (and be taxed) than selling your own things; tax and platform reporting rules differ by country, so tell them to check their own country's rules."],
    "Online help for small businesses": [
        "Reasoning, not a statistic: most small businesses have no employees, so owners do their own admin. Cafes, salons, tradespeople and online shops lose time on messages, bookings and social media and will pay to hand it over."],
    "Etsy seller": [
        "Etsy charges a listing fee, a transaction fee and payment processing on each sale; the exact amounts depend on the country, so tell them to check Etsy's current fees and build roughly 10% fees plus shipping into the price.",
        "Categories vendors name as consistently strong on Etsy: personalized jewelry and gifts, custom clothing, wall art and printable digital downloads, home decor. These are also crowded, so a narrow niche beats a broad one (reasoning).",
        "Reasoning, not a statistic: personalized and made-to-order items let you charge more than mass-produced ones, and digital downloads need no stock or shipping."],
    "Tutoring and homework help": [
        "Reasoning, not a statistic: demand for tutoring peaks before exams and for the school years with the biggest tests. Parents pay more for a clear subject and a clear result than for general help.",
        "Rates differ a lot by country, subject and level: tell them to check what local tutors or tutoring platforms charge."],
}

# Concrete options the AI draws from when it suggests what to do, what to sell or what to charge. # Not country-specific and without prices. Lists are reasoning, not data.
IDEA_MENUS = {
    "Odd jobs and furniture assembly": [
        "Jobs people pay for (reasoning, not data): TV mounting, furniture assembly, putting up shelves, curtain rails, hanging pictures or mirrors, fixing doors or handles, small tiling or regrouting, a garden tidy. Price per job rather than per hour, and check what local handymen charge.",
        "Many handymen set a minimum call-out, so bundle small jobs into one visit.",
        "Best money for a beginner (reasoning): jobs paid per job that take 1-2 hours with few tools, such as TV mounting, shelves, curtain rails, mirrors, or a bed plus wardrobe in one visit. Weak: single small jobs and ladder work.",
        "Avoid as a beginner: electrics, gas and plumbing. They need qualifications and insurance, so tell them to check."],
    "Reselling on eBay and Poshmark": [
        "Items people often resell (reasoning, not data): branded sneakers (Nike, Adidas, New Balance), sportswear and outdoor jackets, vintage denim, kids' branded clothes, Lego sets, retro games. Where to find stock: flea markets, second-hand and thrift stores in wealthier areas, house clearances, your own wardrobe.",
        "Profit rule: buy price + platform fees + shipping + your time must leave a clear gain. Tell them to check each platform's current fees."],
    "Dog walking and pet sitting": [
        "Jobs to choose from (reasoning): midday walks for people working long hours, group walks of 2-4 dogs (more income per hour than single walks), puppy visits, drop-in feeding for cats, holiday stays at the owner's home. Tell them to check insurance and local rules before taking several dogs."],
    "Online help for small businesses": [
        "Tasks owners hand over (reasoning): answering customer messages, managing bookings, updating opening hours and listings, posting on Instagram and Facebook, invoices in a spreadsheet, adding products to an online shop. Best first customers: salons, cafes and tradespeople near you, because they can be reached in person."],
    "Etsy seller": [
        "Products to choose from (reasoning, not data): personalized jewelry or name necklaces, custom printed t-shirts and tote bags, printable wall art and planners (digital, no stock), personalized gifts for birthdays and weddings, handmade candles or cards. Print-on-demand partners let you start without stock, with lower margins.",
        "Profit rule: price = materials + Etsy fees (about 10%) + shipping + your time. Photos and a narrow niche matter most for the first sales. Tell them to check their own country's tax rules for small sellers."],
    "Tutoring and homework help": [
        "Subjects and students to choose from (reasoning): school math and languages (the final school years are the busiest), exam-year sciences, primary reading and math, English practice for learners. Online sessions let you reach families in London and other big cities, where tuition is more common."],
}

# General context the AI co-creator can draw on for ANY idea, including the participant's own. Not country-specific: names and reasoning only,
# no statistics, prices or laws. Tax, legal and licensing points are always "check the rules where you live".
UK_GENERAL = [
    "Where to find first customers (reasoning): go to where that customer group already spends time. Examples of channels, in no order: "
    "a neighborhood app, a community or marketplace listing, a messaging group (student housing, street, workplace), a noticeboard in a cafe, library or shop, "
    "a social media account, a second-hand or handmade marketplace, a trade or tutoring listing site, word of mouth. The channel must fit the customer, "
    "not the other way round.",
    "Taking bookings and payment (reasoning): a booking page such as Calendly or Google Calendar, a payment link (Stripe, PayPal, SumUp or a local equivalent), bank transfer, "
    "WhatsApp Business auto-replies. Posting goods: the national post service or a parcel locker or courier that is common where they live.",
    "Timing (reasoning): the start of the university or school year, big shopping seasons such as the winter holidays, exam seasons, school holidays, "
    "public holidays, the long summer break for students; evenings and weekends suit people with shifts. Adapt to the participant's country and calendar.",
    "Rules to mention only when relevant, always as 'check the rules where you live': small-income and tax thresholds; work with children may need a background check; "
    "work in other people's homes is safer with liability insurance; food made at home may need registration; boarding animals at home may need a license.",
    "Places (reasoning): big cities have more customers and more competition; student towns have many renters and busy people; smaller towns have less competition "
    "and word of mouth works faster. Use the participant's own city, currency and everyday words if they share them; if not, stay general and say 'roughly'.",
]

# Everyone works on the same idea (1-based position in the list above). Set ASSIGNED_IDEA in Render to change it.
DEFAULT_ASSIGNED_IDEA = 3

# The project plan: a Business Model Canvas (Osterwalder & Pigneur) for a project the participant could realistically pursue with their own resources. The boxes unlock
# one by one in the classical working order: customer segments, value propositions, channels, customer relationships,
# revenue streams, key resources, key activities, key partnerships, cost structure, and the concrete first steps (the tenth box, below the canvas). (Keys of the unchanged concepts were kept.)
EXAMPLE_BUSINESS = "a mobile bike-repair project"
BLOCKS = [
    {"key": "customers", "title": "Customer segments", "lean": "Business Model Canvas", "hybrid": False,
     "question": "For whom are you creating value? Who are your most important customers?",
     "tips": ["Pick one narrow group, not everyone.", "What sets this group apart from other people?",
              "Where could you find ten of them this week?"],
     "example": "Students in my student housing who cycle to lectures and can't leave a bike at a shop for days."},
    {"key": "uvp", "title": "Value propositions", "lean": "Business Model Canvas", "hybrid": False,
     "question": "What value do you deliver to your customers? Which of their problems do you help to solve, and which needs do you satisfy?",
     "tips": ["Say what they get, not what you do.", "Which problem of theirs does it solve?",
              "Would it still beat a shop or a friend who can help?"],
     "example": "Your bike fixed at your door in 30 minutes, for a price you know in advance."},
    {"key": "channels", "title": "Channels", "lean": "Business Model Canvas", "hybrid": False,
     "question": "Through which channels do your customers want to be reached, and how will you reach them?",
     "tips": ["Name the exact place: a group, a platform, a street.", "Which channel is free and quick?",
              "How do they book and pay?"],
     "example": "Two student group chats and flyers in student housing. They book by text and pay by transfer."},
    {"key": "relationships", "title": "Customer relationships", "lean": "Business Model Canvas", "hybrid": False,
     "question": "What type of relationship would your customers expect from you, and how will you win and keep them?",
     "tips": ["Personal contact, self-service, or something in between?", "How will you get a first customer?",
              "What would make someone come back or recommend you?"],
     "example": "Personal: I text each customer before and after a job and ask them to tell their flatmates."},
    {"key": "income", "title": "Revenue streams", "lean": "Business Model Canvas", "hybrid": False,
     "question": "For what value would your customers really be willing to pay, and how would they pay?",
     "tips": ["Price per job, hour or item?", "How many customers a month make it worth your time?",
              "Will anyone come back and pay again?"],
     "example": "A flat fee per job plus parts at cost. Eight jobs a month would be worth my evenings."},
    {"key": "resources", "title": "Key resources", "lean": "Business Model Canvas", "hybrid": False,
     "question": "Which key resources does your project need to deliver its value, reach customers and earn revenue?",
     "tips": ["Think of tools, skills, money, contacts and a phone or website.", "What do you already own?",
              "What is the one thing you could not start without?"],
     "example": "A tool kit, a bike stand, my repair skills and a phone for bookings."},
    {"key": "activities", "title": "Key activities", "lean": "Business Model Canvas", "hybrid": False,
     "question": "What are the most important things you must do to make the project work?",
     "tips": ["List the 2 or 3 things you would do every week.", "Keep it to what you can do alone in your spare hours.",
              "Which activity could you test this week?"],
     "example": "Fixing bikes, answering booking messages and restocking parts."},
    {"key": "partners", "title": "Key partnerships", "lean": "Business Model Canvas", "hybrid": False,
     "question": "Who would be your key partners and suppliers, and what would you get from them?",
     "tips": ["Who sells you what you need?", "Who could send you customers?",
              "Which part would be cheaper or easier with a partner?"],
     "example": "A local parts shop for discounts and the student union, which could share my number."},
    {"key": "costs", "title": "Cost structure", "lean": "Business Model Canvas", "hybrid": False,
     "question": "What are the most important costs, and which resources or activities are the most expensive?",
     "tips": ["What must you buy before the first customer?", "Which costs come back every month (fees, travel, supplies)?",
              "What is the cheapest way to start?"],
     "example": "Tools and spare parts to start, then travel and parts top-ups each month."},
    {"key": "steps", "title": "Concrete steps", "lean": "Business Model Canvas", "hybrid": False,
     "question": "What are the first concrete steps you would take in the coming weeks to get this project started?",
     "tips": ["Name two or three actions you could do this week.", "Put them in the order you would do them.",
              "Make each step small enough to finish in one evening."],
     "example": "1) Ask five students in my building if they would use this. 2) Buy the basic tools. 3) Post my first offer in two group chats."},
]
BLOCK_KEYS = [b["key"] for b in BLOCKS]
ICONS = {}   # no icons or emojis anywhere in the interface
for _b in BLOCKS:
    _b["icon"] = ICONS.get(_b["key"], "")

BLOCK_BY_KEY = {b["key"]: b for b in BLOCKS}
MIN_WORDS_TO_UNLOCK = 3   # a box must have this many words before the next box unlocks
MIN_FILLED_BOXES = 5      # the slide can only be handed in once this many boxes have text
MAX_BOX_CHARS = 600
THEMES = [
    {"key": "indigo", "name": "Indigo", "color": "#4f46e5"},
    {"key": "teal", "name": "Teal", "color": "#0f766e"},
    {"key": "rose", "name": "Rose", "color": "#be123c"},
    {"key": "amber", "name": "Amber", "color": "#b45309"},
    {"key": "slate", "name": "Slate", "color": "#334155"},
]
THEME_KEYS = [t["key"] for t in THEMES]

TEXT = {
    "intro_title": "Turn your idea into an idea for an entrepreneurial project",
    "intro_lead": ("Take a vague idea for an entrepreneurial project that you have never explored and develop it into a concrete idea. "
                   "Choose a project you could realistically pursue with the time, money, skills and contacts you have."),
    "intro_choose": "Tap an idea to choose it",
    "intro_chosen": "Your choice",
    "intro_task": ("You will build your project plan on a Business Model Canvas. That is a one-page plan with ten short boxes: "
                   "who your customers are, what value you offer them, how you reach them, what relationship you build, how you earn money, "
                   "what resources, activities and partners you need, what it costs, and your first concrete steps. "
                   "Each box you complete unlocks the next."),
    "intro_ai": ("An AI co-creator works with you the whole way. Each time you open a box it tells you what to put in, "
                 "and you can reply, ask for ideas or ask for feedback. You decide what goes into your plan."),
    "intro_noai": ("You will build the plan on your own. Each box comes with guiding questions, tips and an example "
                   "to help you."),
    "intro_time": "You have {minutes} minutes. Your plan is saved automatically while you work.",
    "start": "Start building",
    "canvas_title": "Project plan · Business Model Canvas",
    "your_idea": "Your idea",
    "banner_ai": "Tap the boxes in order, 1 to 10. Your AI co-creator tells you straight what to put in each one and adapts when you share details about yourself. You decide what goes into your plan.",
    "banner_noai": "Tap the boxes in order, 1 to 10. Each box you complete unlocks the next one.",
    "name_label": "Project name",
    "name_placeholder": "Give your project a name",
    "tagline_label": "Your project in one line",
    "tagline_placeholder": "What is your project about, in one sentence?",
    "colour_label": "Plan colour",
    "preview": "Preview plan",
    "preview_title": "Your project plan",
    "close": "Close",
    "hybrid_label": "Project",
    "progress": "{n} of {total} boxes done",
    "locked": "Unlocks after box {num}",
    "empty_box": "Click to start",
    "editor_placeholder": "Write your answer here…",
    "editor_hint": "At least {n} words to continue",
    "done_next": "Done, next box",
    "done_last": "Done, preview my plan",
    "unlocked": "Box unlocked: {name}",
    "all_done": "All ten boxes done. Preview your plan, then submit it.",
    "submit": "Submit project plan",
    "saved": "Saved",
    "need_more": "Please fill in at least {n} boxes before you submit your project plan.",
    "confirm_title": "Submit your project plan?",
    "confirm_text": "You cannot change it afterwards.",
    "confirm_yes": "Yes, submit",
    "confirm_no": "Keep working",
    "timeup": "Time is up. Your project plan has been submitted.",
    "done_title": "Thank you",
    "done_text": "Your project plan has been saved. Take a look at it below. You can download it, and then continue with the short survey.",
    "done_button": "Continue",
    "ai_title": "AI co-creator",
    "ai_opening": ("I am an AI Assistant that can offer you inspiration, collect information, critique your idea, and more. "
                   "The plan is yours, though, and you get to decide what goes into your plan."),
    "ai_placeholder": "Reply to your co-creator…",
    "ai_thinking": "My pick for \"{box}\"…",
    "ai_for_box": "Suggestions for \"{box}\"",
    "ai_use": "Add to my box",
    "ai_used": "Added",
    "ai_quick_more": "More suggestions",
    "ai_quick_feedback": "Give me feedback",
    "ai_quick_start": "Give me first ideas",
    "ai_quick_setup": "Help me set up my project",
    "links_button": "Helpful links",
    "links_title": "Helpful links to set up your project",
    "links_lead": "Sites and tools people use to start a project. Pick what fits your project. Each link opens in a new tab.",
    "links_back": "Back to the guide",
    "ai_back_to": "Back to \"{box}\"",
    "ai_new": "Your co-creator has new suggestions",
    "tab_ai": "Co-creator",
    "tab_guide": "Guide",
    "tab_write": "Write",
    "tab_slide": "Plan",
    "intro_next": "Next",
    "intro_back": "Back",
    "intro_ideas_title": "Five ideas",
    "intro_task_title": "Your task",
    "ai_error": "Sorry, I'm having trouble right now. Please try again in a moment.",
    "ai_disclaimer": "Your conversation is recorded for research purposes. Please don't share your name, address or employer. The AI can make mistakes.",
    "guide_title": "Guide",
    "guide_think": "Things to think about",
    "guide_example": "Example, for {name}",
    "notice": "Your answers are recorded for research purposes. Please don't share your name, address or employer.",
}


# "Money machine" mode (UI_MODE=machine): one screen where the business is a machine that switches on part by part.
# These texts replace the matching TEXT entries and add new ones. The data model (nine boxes) is unchanged.
MACHINE_TEXT = {
    "intro_title": "Build your own money machine",
    "intro_lead": ("Imagine a small business that keeps running while you get on with your life: customers find it, order, "
                   "pay and get served with as little of your time as possible. Below are five side businesses that "
                   "people can start next to studying or a main job. To begin, choose the one you would like "
                   "to turn into your own machine."),
    "intro_task": ("You chose {name}. Now design your machine. It has nine parts: who your customers are, the value you offer, how "
                   "customers find you, the relationship you build, revenue, key resources, key activities, key partners "
                   "and costs. Work on the parts in any order. Each part you finish switches that part of the "
                   "machine on. When you are ready, you start the machine and see a ready-made prototype of your business."),
    "intro_ai": ("Compi, an AI co-creator, works next to your machine. Tap any part and Compi gives you a short, concrete tip, "
                 "and you can ask for another idea or tell Compi what you think. You decide what goes into your machine."),
    "intro_noai": ("You will build the machine on your own. Each part comes with guiding questions, tips and an example "
                   "to help you brainstorm."),
    "canvas_title": "Your money machine",
    "banner_ai": "Compi, your AI co-creator, is ready. Tap any part of the machine for a quick tip.",
    "banner_noai": "Tap any part of the machine to switch it on. You can work on the parts in any order.",
    "ai_opening": "Hi, I'm Compi, your AI co-creator. Your idea: {idea}. Tap any part of the machine and we'll build it together, one quick move at a time.",
    "ai_title": "Compi",
    "ai_role": "AI co-creator",
    "ai_quick_more": "Another idea",
    "ai_quick_feedback": "What is weak here?",
    "ai_quick_start": "Give me first ideas",
    "ai_use": "Tap to answer",
    "ai_used": "Sent",
    "ai_placeholder": "Ask Compi…",
    "tab_machine": "Machine",
    "unlocked": "Part online: {name}",
    "m_power": "Machine power",
    "m_parts": "{n} of {total} parts online",
    "m_coins": "Demo coins",
    "m_demo": "Demo animation: the coins are not money and not a forecast of what you could earn.",
    "m_offline": "Offline",
    "m_online": "Online",
    "m_tap": "Tap a part of the machine to switch it on.",
    "m_start": "Start the machine",
    "m_need": "Switch on at least {n} parts before you start the machine.",
    "m_boot1": "Checking your parts…",
    "m_boot2": "Connecting customers, orders and payments…",
    "m_boot3": "Your machine is running.",
    "m_proto_title": "Your prototype is ready",
    "m_proto_lead": "Built only from your own words. This is what your business could look like.",
    "m_proto_tag": "Prototype",
    "m_offer": "Imagine this finished prototype could be yours to keep, free of charge. Two quick questions.",
    "m_scale_q": "How much would you like to turn this prototype into a real business of your own?",
    "m_scale_lo": "Not at all",
    "m_scale_hi": "Very much",
    "m_take_q": "Would you take the prototype if you could?",
    "m_take_yes": "Yes, I would take it",
    "m_take_no": "No, I would leave it",
    "m_finish": "Submit and continue",
    "m_keep": "Keep building",
    "m_close": "Done",
    "m_empty_proto": "Not written yet",
    "m_notes": "Behind the scenes (not on the website)",
}


# "Pitch challenge" mode (UI_MODE=pitch): same nine boxes and one-page canvas, framed as a challenge to build a great pitch
# for a side hustle that could make a profit in the participant's area. Shorter texts, plus short animated mini-videos.
PITCH_TEXT = {
    "intro_title": "The Side Hustle Pitch Challenge",
    "intro_lead": ("Your challenge: build a great pitch for a side hustle that could make a profit where you live. "
                   "Pick one idea to start."),
    "intro_task": ("You chose {name}. Fill in nine short boxes, each takes about two minutes. At the end you have a "
                   "one-page pitch with your own name, tagline and colour."),
    "intro_ai": "Compi, an AI co-creator, gives you a quick, concrete tip for every box. You decide what goes in the pitch.",
    "intro_noai": "Every box comes with a few questions, tips and an example. You decide what goes in the pitch.",
    "start": "Start the challenge",
    "canvas_title": "Your pitch",
    "banner_ai": "Challenge on: build a pitch for a side hustle that could profit in your area. Compi, your AI co-creator, is ready.",
    "banner_noai": "Challenge on: build a pitch for a side hustle that could profit in your area. Fill in the boxes one by one.",
    "name_label": "Project name", "tagline_label": "Your project in one line", "colour_label": "Pitch colour",
    "preview": "Preview pitch", "preview_title": "Your pitch",
    "submit": "Hand in my pitch",
    "need_more": "Please fill in at least {n} boxes before you hand in your pitch.",
    "confirm_title": "Hand in your pitch?", "confirm_text": "You cannot change it afterwards.",
    "timeup": "Time is up. Your pitch has been handed in.",
    "done_text": "Your pitch has been saved. You are being taken to the short survey now.",
    "done_last": "Done, preview my pitch",
    "all_done": "All nine boxes done. Preview your pitch, then hand it in.",
    "tab_slide": "Pitch",
    "ai_opening": "Hi, I'm Compi, your AI co-creator. Your idea: {idea}. Open any box and we'll build it together, one quick move at a time.",
    "ai_title": "Compi", "ai_role": "AI co-creator", "ai_quick_more": "Another idea", "ai_quick_feedback": "What is weak here?", "ai_quick_start": "Give me first ideas",
    "ai_placeholder": "Ask Compi…", "tab_ai": "Compi", "ai_new": "Compi has a new tip",
    "intro_time": ("You have {minutes} minutes. Your pitch is saved automatically while you work. When you hand it in, or when "
                   "time is up, you are taken to the short survey automatically. Please don't use the back button."),
    "v_intro": "Watch the 20-second brief",
    "v_watch": "Watch the 20-second tip",
    "v_replay": "Watch again", "v_close": "Close", "v_skip": "Skip", "v_next": "Next", "v_pause": "Pause", "v_play": "Play",
    "v_end": "Now it's your turn.",
}

# "Shop on the map" mode (UI_MODE=shop): the machine screen, re-skinned as a business on a map of the participant's area and
# framed as the pitch challenge. Layered on top of MACHINE_TEXT and PITCH_TEXT.
SHOP_TEXT = {
    "intro_task": ("You chose {name}. Your business sits on a map of your area. It has nine places to fill in, about two minutes "
                   "each, in any order: customers, value, channels, relationships, revenue, resources, activities, partners "
                   "and costs. Each place you finish opens on the map. When you are ready, "
                   "submit your project plan."),
    "intro_noai": "Each place comes with a few questions, tips and an example. You decide what goes in the pitch.",
    "banner_ai": "Challenge on: build a pitch for a side hustle that could profit in your area. Tap any place on the map. Compi, your AI co-creator, is ready.",
    "banner_noai": "Challenge on: build a pitch for a side hustle that could profit in your area. Tap any place on the map to work on it.",
    "tab_machine": "Map",
    "unlocked": "Place open: {name}",
    "m_parts": "{n} of {total} places open",
    "m_coins": "Demo visitors",
    "m_demo": "Demo animation: the visitors are not real customers and not a forecast of what you could earn.",
    "m_offline": "Closed", "m_online": "Open",
    "m_tap": "Tap a place on the map to work on it.",
    "m_start": "Submit project plan",
    "m_need": "Open at least {n} places before you submit your project plan.",
    "m_boot1": "Checking your plan…",
    "m_boot2": "Putting your project plan together…",
    "m_boot3": "Your project plan is ready.",
    "m_proto_title": "Your project plan",
    "m_proto_lead": "Download your plan to keep it. Press Keep working to continue brainstorming in a new tab, with no time limit, while you finish the survey here.",
    "m_proto_tag": "Prototype",
    "m_notes": "Notes",
    "m_offer": "Imagine this pitch page could be yours to keep, free of charge. Two quick questions.",
    "m_scale_q": "How much would you like to turn this pitch into a real business of your own?",
    "m_take_q": "Would you take the pitch page if you could?",
    "m_take_yes": "Yes, I would take it", "m_take_no": "No, I would leave it",
    "m_keep": "Keep working",
    "m_download": "Download project plan",
    "m_submit_note": "Press Submit and continue to go to the short survey. Or press Keep working: your plan is submitted, a new tab opens where you can keep brainstorming with no time limit, and this tab continues to the survey."
}


# Mini-videos were removed (they added no value and were too long).
VIDEOS = {}


# "Helpful links" page: shown to the no-AI group on the continue-working screen (after the hand-in), the counterpart of Compi's
# "Help me set up my business". Every click is logged (events: link_click, detail = id; links_opened) and exported (summary + link_clicks.csv).
LINKS = [
    {"title": "Sell things online", "items": [
        {"id": "poshmark", "label": "Poshmark", "url": "https://poshmark.com/", "what": "Sell second-hand clothes and more"},
        {"id": "ebay", "label": "eBay", "url": "https://www.ebay.com/", "what": "Auctions and fixed-price listings"},
        {"id": "depop", "label": "Depop", "url": "https://www.depop.com/", "what": "Fashion and vintage resale"},
        {"id": "fb_marketplace", "label": "Facebook Marketplace", "url": "https://www.facebook.com/marketplace/", "what": "Sell locally, collection in person"},
        {"id": "gumtree", "label": "Gumtree", "url": "https://www.gumtree.com/", "what": "Local ads for goods and services"}]},
    {"title": "Find customers and offer a service", "items": [
        {"id": "nextdoor", "label": "Nextdoor", "url": "https://nextdoor.com/", "what": "Neighborhood app for local requests"},
        {"id": "rover", "label": "Rover", "url": "https://www.rover.com/", "what": "Dog walking and pet sitting"},
        {"id": "tailster", "label": "Tailster", "url": "https://www.tailster.com/", "what": "Pet care listings"},
        {"id": "superprof", "label": "Superprof", "url": "https://www.superprof.com/", "what": "Tutoring and lessons"},
        {"id": "fiverr", "label": "Fiverr", "url": "https://www.fiverr.com/", "what": "Offer online services and small tasks"},
        {"id": "upwork", "label": "Upwork", "url": "https://www.upwork.com/", "what": "Freelance tasks for small businesses"}]},
    {"title": "Take bookings and payments", "items": [
        {"id": "calendly", "label": "Calendly", "url": "https://calendly.com/", "what": "A booking page customers can use"},
        {"id": "sumup", "label": "SumUp", "url": "https://www.sumup.com/", "what": "Take card payments and payment links"},
        {"id": "paypal", "label": "PayPal", "url": "https://www.paypal.com/", "what": "Online payments and invoices"},
        {"id": "stripe_links", "label": "Stripe Payment Links", "url": "https://stripe.com/payment-links", "what": "A link customers pay through"}]},
    {"title": "Look professional", "items": [
        {"id": "canva", "label": "Canva", "url": "https://www.canva.com/", "what": "Logo, posters and social media posts"},
        {"id": "linktree", "label": "Linktree", "url": "https://linktr.ee/", "what": "One page with all your links"},
        {"id": "google_business", "label": "Google Business Profile", "url": "https://www.google.com/business/", "what": "Show up on Google and Maps"}]},
]


def texts(mode):
    """The text table for the chosen interface mode: True or "machine", "pitch", "shop", otherwise the default canvas."""
    if mode is True or mode == "machine":
        return {**TEXT, **MACHINE_TEXT}
    if mode == "pitch":
        return {**TEXT, **PITCH_TEXT}
    if mode == "shop":
        return {**TEXT, **MACHINE_TEXT, **PITCH_TEXT, **SHOP_TEXT}
    return TEXT


# Broad starter ideas the participants may write about. A participant's own idea text is matched to one of these so the AI co-creator can
# draw on information about profitable opportunities for it (the facts and menus above). Unmatched ideas get the general context only.
BROAD_IDEA_KEYWORDS = {
    "Tutoring and homework help": ["tutor", "teach", "lesson", "homework", "coaching pupils", "gcse", "a-level", "exam prep"],
    "Etsy seller": ["etsy", "handmade", "crafts", "personalis", "personaliz", "jewell", "print on demand", "printable", "sticker", "candle"],
    "Dog walking and pet sitting": ["dog", "pet sit", "pet-sit", "puppy", "pet walk", "walker"],
    "Online help for small businesses": ["virtual assistant", "social media manag", "admin for small", "bookkeep"],
    "Reselling on eBay and Poshmark": ["vinted", "ebay", "poshmark", "resell", "reselling", "depop"],
    "Odd jobs and furniture assembly": ["odd job", "handyman", "flat-pack", "flat pack", "furniture", "assembly"],
}


def broad_idea_key(idea):
    """Which broad idea (a key of IDEA_FACTS) a participant's idea belongs to, or None."""
    name = (idea or {}).get("name") or ""
    if name in IDEA_FACTS:
        return name
    text = (name + " " + ((idea or {}).get("what") or "")).lower()
    for key, words in BROAD_IDEA_KEYWORDS.items():
        if any(w in text for w in words):
            return key
    return None
