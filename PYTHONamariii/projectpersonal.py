
"""
REAL LIFE STUFF YOU SHOULD KNOW  -  tkinter edition (game-show style)
Run with:  python real_life_quiz_gui.py

Features
  * Real-life scenario questions with a big emoji "scene" for each one
  * Every category has its own color theme; answer buttons are color-coded
  * BRAVO banner + confetti explosion on every correct answer
  * 20-second timer, speed bonus, streak bonus
  * Hints and 50/50 lifelines (they cut that question's base points in half)
  * TRANSLATOR: English / Shqip (Albanian) / Deutsch (German)
      - pick a language on the start screen
      - switch any time during a question with the language button or the L key
  * Keyboard: 1-4 (or A-D) answer, H hint, F 50/50, L language, Enter/Space next

Adding another language: add an entry to LANGS, a full dict to UI, and a list
of 16 translated questions to TRANS (same order as QUESTIONS). The asserts at
the bottom of the data section will tell you if anything is missing.
"""

import math
import random
import tkinter as tk

# ---------- Look & feel ----------
BG = "#14123a"
CARD = "#312e81"
ACCENT = "#fbbf24"
TEXT = "#f8fafc"
MUTED = "#a5b4fc"
GOOD = "#16a34a"
BAD = "#dc2626"
DIM = "#3b3a63"

CONFETTI = ["#fbbf24", "#f472b6", "#34d399", "#60a5fa", "#f87171", "#a78bfa", "#fb923c", "#22d3ee"]

# (normal, hover) colors for answer buttons A-D
ANSWER_COLORS = [
    ("#e11d48", "#fb7185"),
    ("#2563eb", "#60a5fa"),
    ("#d97706", "#fbbf24"),
    ("#9333ea", "#c084fc"),
]

# category: (icon, card color, accent color)
THEMES = {
    "Money": ("💰", "#064e3b", "#34d399"),
    "Health": ("❤️", "#831843", "#f472b6"),
    "First Aid": ("🩹", "#7f1d1d", "#fb7185"),
    "Safety": ("🚨", "#7c2d12", "#fb923c"),
    "Home": ("🏠", "#1e3a8a", "#60a5fa"),
    "Cooking": ("🍳", "#78350f", "#fbbf24"),
    "Digital Life": ("💻", "#4c1d95", "#a78bfa"),
}

# ---------- Game settings ----------
QUESTION_TIME = 20.0
QUESTIONS_PER_GAME = 10
HINTS_PER_GAME = 3
FIFTY_PER_GAME = 2
LETTERS = ["A", "B", "C", "D"]
CHEERS = ["BRAVO!", "AMAZING!", "PERFECT!", "GENIUS!", "WOW!", "NAILED IT!"]

# ---------- Languages ----------
LANGS = {"en": "English", "sq": "Shqip", "de": "Deutsch"}
LANG_CODES = list(LANGS)

UI = {
    "en": {
        "t1": "REAL LIFE STUFF", "t2": "YOU SHOULD KNOW",
        "r1": "⏱  20 seconds per question. Faster answers earn bonus points.",
        "r2": "🔥  Answer correctly in a row for streak bonuses.",
        "r3": "🎉  Every right answer sets off a BRAVO confetti blast!",
        "r4": "💡  3 hints and ✂ 2 fifty-fifty lifelines per game",
        "r5": "      (using one cuts that question's base points in half).",
        "r6": "⌨  Keys: 1-4 answer, H hint, F 50/50, L language, Enter for next.",
        "start": "Start Game", "language": "Language",
        "q_of": "Question {n} / {total}", "streak": "Streak",
        "next": "Next", "hint": "Hint", "fifty": "50/50",
        "wrong": "Not quite!", "wrong_sub": "The right answer is highlighted.",
        "timeup": "Time's up!", "timeup_sub": "The right answer is highlighted.",
        "final": "Game over!", "score": "Final score", "correct": "Correct answers",
        "best": "Best streak", "again": "Play again",
        "rate_hi": "You're ready for real life! 🏆",
        "rate_mid": "Pretty good, keep learning! 👍",
        "rate_lo": "Lots left to learn. Try again! 📚",
        "cat": {"Money": "Money", "Health": "Health", "First Aid": "First Aid",
                "Safety": "Safety", "Home": "Home", "Cooking": "Cooking",
                "Digital Life": "Digital Life"},
    },
    "sq": {
        "t1": "GJËRA TË JETËS", "t2": "QË DUHET T'I DISH",
        "r1": "⏱  20 sekonda për pyetje. Përgjigjet më të shpejta marrin pikë bonus.",
        "r2": "🔥  Përgjigju saktë me radhë për bonus serie.",
        "r3": "🎉  Çdo përgjigje e saktë shkakton një shpërthim konfeti BRAVO!",
        "r4": "💡  3 sugjerime dhe ✂ 2 jetë shpëtimi 50/50 për lojë",
        "r5": "      (përdorimi i njërës ia përgjysmon pikët bazë pyetjes).",
        "r6": "⌨  Tastet: 1-4 përgjigje, H sugjerim, F 50/50, L gjuha, Enter tjetra.",
        "start": "Fillo lojën", "language": "Gjuha",
        "q_of": "Pyetja {n} / {total}", "streak": "Seria",
        "next": "Tjetra", "hint": "Sugjerim", "fifty": "50/50",
        "wrong": "Jo ashtu!", "wrong_sub": "Përgjigja e saktë është e theksuar.",
        "timeup": "Koha mbaroi!", "timeup_sub": "Përgjigja e saktë është e theksuar.",
        "final": "Loja mbaroi!", "score": "Pikët totale", "correct": "Përgjigje të sakta",
        "best": "Seria më e mirë", "again": "Luaj përsëri",
        "rate_hi": "Je gati për jetën reale! 🏆",
        "rate_mid": "Mjaft mirë, vazhdo të mësosh! 👍",
        "rate_lo": "Ke ende shumë për të mësuar. Provo përsëri! 📚",
        "cat": {"Money": "Paraja", "Health": "Shëndeti", "First Aid": "Ndihma e parë",
                "Safety": "Siguria", "Home": "Shtëpia", "Cooking": "Gatimi",
                "Digital Life": "Jeta dixhitale"},
    },
    "de": {
        "t1": "WISSEN FÜRS", "t2": "ECHTE LEBEN",
        "r1": "⏱  20 Sekunden pro Frage. Schnelle Antworten bringen Bonuspunkte.",
        "r2": "🔥  Mehrere richtige Antworten in Folge geben Serienbonus.",
        "r3": "🎉  Jede richtige Antwort löst ein BRAVO-Konfetti aus!",
        "r4": "💡  3 Hinweise und ✂ 2 Joker (50/50) pro Spiel",
        "r5": "      (ein Joker halbiert die Grundpunkte der Frage).",
        "r6": "⌨  Tasten: 1-4 Antwort, H Hinweis, F 50/50, L Sprache, Enter weiter.",
        "start": "Spiel starten", "language": "Sprache",
        "q_of": "Frage {n} / {total}", "streak": "Serie",
        "next": "Weiter", "hint": "Hinweis", "fifty": "50/50",
        "wrong": "Leider falsch!", "wrong_sub": "Die richtige Antwort ist markiert.",
        "timeup": "Zeit abgelaufen!", "timeup_sub": "Die richtige Antwort ist markiert.",
        "final": "Spiel vorbei!", "score": "Endpunktzahl", "correct": "Richtige Antworten",
        "best": "Beste Serie", "again": "Nochmal spielen",
        "rate_hi": "Du bist bereit fürs echte Leben! 🏆",
        "rate_mid": "Ganz gut, lern weiter! 👍",
        "rate_lo": "Noch viel zu lernen. Versuch's nochmal! 📚",
        "cat": {"Money": "Geld", "Health": "Gesundheit", "First Aid": "Erste Hilfe",
                "Safety": "Sicherheit", "Home": "Zuhause", "Cooking": "Kochen",
                "Digital Life": "Digitales Leben"},
    },
}

QUESTIONS = [
    {
        "category": "Money", "scene": "🏦💵",
        "q": "You just got your first real paycheck and want to start investing. What should come first?",
        "options": [
            "Build an emergency fund (about 3-6 months of expenses)",
            "Buy whatever stock is trending",
            "Pay only the minimum on all debts",
            "Put everything in crypto",
        ],
        "answer": 0,
        "hint": "Think safety net first, growth second. What protects you if you lose your income?",
        "tip": "An emergency fund keeps you from selling investments or borrowing when life surprises you.",
    },
    {
        "category": "Money", "scene": "💳😰",
        "q": "Your credit card bill arrives and you only pay the minimum every month. What happens?",
        "options": [
            "The debt disappears in a few months",
            "You pay a lot of extra interest and stay in debt for years",
            "The bank lowers your interest rate",
            "Nothing, it's the same as paying in full",
        ],
        "answer": 1,
        "hint": "The bank earns money on whatever balance you leave unpaid.",
        "tip": "Interest keeps piling up on the remaining balance. Pay in full whenever you can.",
    },
    {
        "category": "Money", "scene": "📊🧾",
        "q": "You're building a budget with the popular 50/30/20 rule. Where does the 20% go?",
        "options": ["Fun and hobbies", "Rent", "Savings and paying off debt", "Groceries"],
        "answer": 2,
        "hint": "Needs and wants are already taken. This part is for your future self.",
        "tip": "50% needs, 30% wants, 20% savings/debt. It's a starting point, not a law.",
    },
    {
        "category": "Health", "scene": "🧼🙌",
        "q": "You're washing your hands before dinner. How long should you scrub with soap?",
        "options": ["2 seconds", "At least 20 seconds", "5 seconds", "Only until the soap is gone"],
        "answer": 1,
        "hint": "About as long as singing 'Happy Birthday' twice.",
        "tip": "Scrub palms, backs of hands, between fingers, and under nails.",
    },
    {
        "category": "Health", "scene": "😴🌙",
        "q": "You keep staying up until 3 a.m. About how much sleep do most adults actually need?",
        "options": ["4-5 hours", "5-6 hours", "7-9 hours", "10-12 hours"],
        "answer": 2,
        "hint": "Not a power nap, and not hibernation. Aim for the middle.",
        "tip": "Consistently sleeping less hurts memory, mood, and your immune system.",
    },
    {
        "category": "First Aid", "scene": "🍳🖐️",
        "q": "You grab a hot pan handle and burn your hand a little. What do you do first?",
        "options": [
            "Put butter on it",
            "Pop any blisters",
            "Cool it under running water for 10-20 minutes",
            "Cover it with ice directly",
        ],
        "answer": 2,
        "hint": "Think cool and gentle. Nothing greasy, nothing freezing.",
        "tip": "Cool (not ice-cold) running water. Butter traps heat, and ice can damage skin.",
    },
    {
        "category": "First Aid", "scene": "🤧🩸",
        "q": "Your friend's nose suddenly starts bleeding. What's the best move?",
        "options": [
            "Tilt the head back",
            "Lean forward and pinch the soft part of the nose for about 10 minutes",
            "Lie flat on the back",
            "Stuff tissue as deep as possible",
        ],
        "answer": 1,
        "hint": "You don't want the blood running down the throat.",
        "tip": "Lean forward, pinch the soft part, breathe through the mouth. See a doctor if it won't stop.",
    },
    {
        "category": "Safety", "scene": "⛽👃",
        "q": "You walk into the kitchen and smell gas. What should you do?",
        "options": [
            "Flip the light switch to see better",
            "Light a candle to find the leak",
            "Leave, avoid switches and flames, and call for help from outside",
            "Ignore it, it'll go away",
        ],
        "answer": 2,
        "hint": "Sparks are the enemy. Get away from the source first.",
        "tip": "Even a tiny spark from a switch can ignite gas. Get out first, call from a safe distance.",
    },
    {
        "category": "Safety", "scene": "🔥💨",
        "q": "There's a fire and the room is filling with smoke. How should you move?",
        "options": [
            "Stand up straight and run",
            "Stay low, where the air is clearer",
            "Hold your breath and go through the thickest smoke",
            "Hide in a closet",
        ],
        "answer": 1,
        "hint": "Heat rises, and so does smoke.",
        "tip": "Smoke and hot gases rise, so the cleanest air is near the floor.",
    },
    {
        "category": "Home", "scene": "🔔🏠",
        "q": "You can't remember the last time you tested your smoke detector. How often should you?",
        "options": ["Once a year", "Every 5 years", "Monthly", "Never, they're automatic"],
        "answer": 2,
        "hint": "A detector with a dead battery protects no one. Think 'often'.",
        "tip": "Test monthly, replace batteries as needed, and replace the whole unit about every 10 years.",
    },
    {
        "category": "Cooking", "scene": "🍗👩‍🍳",
        "q": "You're cooking chicken for dinner guests. What internal temperature makes it safe?",
        "options": ["50°C / 120°F", "60°C / 140°F", "74°C / 165°F", "100°C / 212°F"],
        "answer": 2,
        "hint": "Hotter than a hot bath, but well below boiling water.",
        "tip": "Use a food thermometer in the thickest part. Color alone isn't a reliable guide.",
    },
    {
        "category": "Cooking", "scene": "🍕🎉",
        "q": "The party's over and leftovers are sitting on the counter. How long is cooked food safe out?",
        "options": ["Up to 2 hours", "6 hours", "Overnight", "As long as it still smells fine"],
        "answer": 0,
        "hint": "Bacteria multiply fastest between 'fridge cold' and 'oven hot'. Shorter is better.",
        "tip": "Refrigerate leftovers within 2 hours (1 hour if it's very hot out).",
    },
    {
        "category": "Cooking", "scene": "🍟🔥",
        "q": "You're frying and the oil in the pan catches fire. What do you do?",
        "options": [
            "Throw water on it",
            "Turn off the heat and cover the pan with a lid",
            "Carry it outside",
            "Fan the flames to blow them out",
        ],
        "answer": 1,
        "hint": "Fire needs oxygen, and water plus hot oil is a disaster.",
        "tip": "Smother it with a lid and turn off the heat. Never use water, and never carry a burning pan.",
    },
    {
        "category": "Digital Life", "scene": "📞🕵️",
        "q": "A 'bank agent' calls and asks for the verification code you just got by text. You should...",
        "options": [
            "Read it out, they sound official",
            "Never share it. Hang up and contact the company yourself",
            "Share only half of it",
            "Post it online to prove it's you",
        ],
        "answer": 1,
        "hint": "Real companies already know who they are. They don't need your code.",
        "tip": "Real companies never need your one-time codes. This is a very common scam.",
    },
    {
        "category": "Digital Life", "scene": "🔐🔑",
        "q": "You're setting up passwords for your accounts. Which is the strongest approach?",
        "options": [
            "One easy password everywhere",
            "Your birthday plus '123'",
            "Long unique passwords in a password manager, plus two-factor authentication",
            "Changing one letter each time",
        ],
        "answer": 2,
        "hint": "Two defenses beat one, and reusing passwords is the enemy.",
        "tip": "Reusing passwords means one data breach can unlock all your accounts.",
    },
    {
        "category": "Digital Life", "scene": "📧⚠️",
        "q": "An email screams 'Account closing! Click this link right now!' What's your best move?",
        "options": [
            "Click quickly before it's too late",
            "Don't use the link. Go to the official site directly or contact the company",
            "Reply with your password to verify",
            "Forward it to all your friends",
        ],
        "answer": 1,
        "hint": "Urgency is a classic trick scammers use to stop you from thinking.",
        "tip": "Phishing messages create panic. Open the official app or site yourself instead.",
    },
]

for _i, _q in enumerate(QUESTIONS):
    _q["id"] = _i


def T(q, o, h, t):
    """Small helper to keep the translation tables compact."""
    return {"q": q, "o": o, "h": h, "t": t}


# Translations, in the SAME ORDER as QUESTIONS. Option order must match too.
TRANS = {
    "sq": [
        T("Sapo more rrogën tënde të parë të vërtetë dhe dëshiron të fillosh të investosh. Çfarë duhet të vijë së pari?",
          ["Krijo një fond emergjence (rreth 3-6 muaj shpenzime)", "Blej aksionin që është në trend",
           "Paguaj vetëm minimumin për të gjitha borxhet", "Fute gjithçka në kriptovaluta"],
          "Mendo së pari rrjetin e sigurisë, pastaj rritjen. Çfarë të mbron nëse humb të ardhurat?",
          "Një fond emergjence të shmang nga shitja e investimeve ose marrja borxh kur jeta të befasojë."),
        T("Të vjen fatura e kartës së kreditit dhe paguan vetëm minimumin çdo muaj. Çfarë ndodh?",
          ["Borxhi zhduket pas pak muajsh", "Paguan shumë interes shtesë dhe mbetesh në borxh për vite",
           "Banka ta ul interesin", "Asgjë, është njësoj si të paguash plotësisht"],
          "Banka fiton para nga çdo bilanc që lë pa paguar.",
          "Interesi vazhdon të grumbullohet mbi bilancin e mbetur. Paguaj plotësisht sa herë të mundesh."),
        T("Po ndërton një buxhet me rregullin e njohur 50/30/20. Ku shkon 20%-ja?",
          ["Argëtim dhe hobi", "Qiraja", "Kursime dhe pagesa e borxheve", "Ushqimet"],
          "Nevojat dhe dëshirat tashmë janë marrë. Kjo pjesë është për veten tënde të së ardhmes.",
          "50% nevoja, 30% dëshira, 20% kursime/borxhe. Është pikënisje, jo ligj."),
        T("Po lan duart para darkës. Sa kohë duhet t'i fërkosh me sapun?",
          ["2 sekonda", "Të paktën 20 sekonda", "5 sekonda", "Vetëm derisa të largohet sapuni"],
          "Sa për të kënduar dy herë 'Happy Birthday'.",
          "Fërkoji pëllëmbët, pjesën e pasme të duarve, mes gishtave dhe nën thonj."),
        T("Vazhdon të rrish zgjuar deri në orën 3 të mëngjesit. Sa gjumë u nevojitet në fakt shumicës së të rriturve?",
          ["4-5 orë", "5-6 orë", "7-9 orë", "10-12 orë"],
          "Jo një sy gjumë i shkurtër, as letargji dimërore. Zgjidh mesin.",
          "Gjumi i pamjaftueshëm vazhdimisht dëmton kujtesën, humorin dhe imunitetin."),
        T("Kap dorezën e një tigani të nxehtë dhe djeg pak dorën. Çfarë bën së pari?",
          ["Vë gjalpë", "Çaj flluskat", "E ftoh nën ujë të rrjedhshëm për 10-20 minuta",
           "E mbuloj drejtpërdrejt me akull"],
          "Mendo freskët dhe butë. Asgjë yndyrore, asgjë e ngrirë.",
          "Ujë i rrjedhshëm i freskët (jo i akullt). Gjalpi e mbyll nxehtësinë, ndërsa akulli mund ta dëmtojë lëkurën."),
        T("Shokut tënd i rrjedh papritur gjak nga hunda. Cila është gjëja më e mirë për të bërë?",
          ["Ia anon kokën pas", "Ta anojë përpara dhe t'i shtrëngojë pjesën e butë të hundës për rreth 10 minuta",
           "Ta shtrish në shpinë", "T'i fusësh shami sa më thellë"],
          "Nuk dëshiron që gjaku të rrjedhë në fyt.",
          "Anohu përpara, shtrëngo pjesën e butë, merr frymë nga goja. Shko te mjeku nëse nuk ndalon."),
        T("Hyn në kuzhinë dhe ndjen erë gazi. Çfarë duhet të bësh?",
          ["Të ndezësh dritën për të parë më mirë", "Të ndezësh një qiri për të gjetur rrjedhjen",
           "Të dalësh, të shmangësh çelësat dhe flakët, dhe të thërrasësh për ndihmë nga jashtë",
           "Ta injorosh, do të largohet vetë"],
          "Shkëndijat janë armiku. Largohu së pari nga burimi.",
          "Edhe një shkëndijë e vogël nga çelësi mund ta ndezë gazin. Dil së pari, thirr nga një distancë e sigurt."),
        T("Ka zjarr dhe dhoma po mbushet me tym. Si duhet të lëvizësh?",
          ["Të ngrihesh drejt dhe të vraposh", "Të qëndrosh poshtë, ku ajri është më i pastër",
           "Të mbash frymën dhe të kalosh nëpër tymin më të dendur", "Të fshihesh në një dollap"],
          "Nxehtësia ngrihet lart, dhe tymi gjithashtu.",
          "Tymi dhe gazrat e nxehta ngrihen, ndaj ajri më i pastër është pranë dyshemesë."),
        T("Nuk e mban mend kur e ke testuar për herë të fundit detektorin e tymit. Sa shpesh duhet ta testosh?",
          ["Një herë në vit", "Çdo 5 vjet", "Çdo muaj", "Kurrë, janë automatikë"],
          "Një detektor me bateri të mbaruar nuk mbron askënd. Mendo 'shpesh'.",
          "Testoje çdo muaj, ndërro bateritë sipas nevojës dhe ndërro të gjithë pajisjen çdo 10 vjet."),
        T("Po gatuan pulë për mysafirët e darkës. Cila temperaturë e brendshme e bën të sigurt?",
          ["50°C / 120°F", "60°C / 140°F", "74°C / 165°F", "100°C / 212°F"],
          "Më e nxehtë se një banjë e ngrohtë, por shumë nën ujin që ziejnë.",
          "Përdor termometër ushqimi në pjesën më të trashë. Ngjyra vetëm nuk është udhëzues i besueshëm."),
        T("Festa mbaroi dhe mbetjet qëndrojnë në banak. Sa kohë është i sigurt ushqimi i gatuar jashtë?",
          ["Deri në 2 orë", "6 orë", "Gjatë gjithë natës", "Sa kohë që ende ka erë të mirë"],
          "Bakteret shumohen më shpejt mes 'të ftohtit të frigoriferit' dhe 'të nxehtit të furrës'. Më pak kohë është më mirë.",
          "Vendosi mbetjet në frigorifer brenda 2 orësh (1 orë nëse jashtë është shumë nxehtë)."),
        T("Po skuq ushqim dhe vaji në tigan merr zjarr. Çfarë bën?",
          ["Hedh ujë sipër", "Fik zjarrin e sobës dhe mbuloj tiganin me kapak", "E nxjerr jashtë",
           "I fryj flakëve për t'i fikur"],
          "Zjarri ka nevojë për oksigjen, dhe uji me vaj të nxehtë është katastrofë.",
          "Mbytë me kapak dhe fik nxehtësinë. Kurrë mos përdor ujë dhe kurrë mos e bart një tigan që digjet."),
        T("Një 'agjent banke' të telefonon dhe kërkon kodin e verifikimit që sapo të erdhi me SMS. Ti duhet...",
          ["Ta lexosh, tingëllojnë zyrtarë", "Të mos e ndash kurrë. Mbylle telefonin dhe kontakto vetë kompaninë",
           "Të ndash vetëm gjysmën", "Ta postosh online për të provuar se je ti"],
          "Kompanitë e vërteta e dinë kush janë. Nuk e kanë nevojë kodin tënd.",
          "Kompanitë e vërteta nuk kanë kurrë nevojë për kodet e tua njëpërdorimshe. Ky është mashtrim shumë i zakonshëm."),
        T("Po vendos fjalëkalime për llogaritë e tua. Cila është qasja më e fortë?",
          ["Një fjalëkalim i thjeshtë kudo", "Ditëlindja jote plus '123'",
           "Fjalëkalime të gjata dhe unike në një menaxher fjalëkalimesh, plus verifikim me dy faktorë",
           "Ndryshimi i një shkronje çdo herë"],
          "Dy mbrojtje janë më të mira se një, dhe ripërdorimi i fjalëkalimeve është armiku.",
          "Ripërdorimi i fjalëkalimeve do të thotë se një rrjedhje e dhënash mund t'i hapë të gjitha llogaritë e tua."),
        T("Një email thërret 'Llogaria po mbyllet! Kliko këtë lidhje tani!' Cila është lëvizja jote më e mirë?",
          ["Të klikosh shpejt përpara se të jetë vonë",
           "Mos e përdor lidhjen. Shko drejtpërdrejt te faqja zyrtare ose kontakto kompaninë",
           "Të përgjigjesh me fjalëkalimin për verifikim", "Ta përcjellësh te të gjithë miqtë"],
          "Urgjenca është një truk klasik që mashtruesit e përdorin për të të ndaluar të mendosh.",
          "Mesazhet e phishing-ut krijojnë panik. Hap vetë aplikacionin ose faqen zyrtare."),
    ],
    "de": [
        T("Du hast gerade dein erstes richtiges Gehalt bekommen und willst mit dem Investieren anfangen. Was kommt zuerst?",
          ["Einen Notfallfonds aufbauen (etwa 3-6 Monatsausgaben)", "Die Aktie kaufen, die gerade im Trend liegt",
           "Bei allen Schulden nur die Mindestrate zahlen", "Alles in Kryptowährungen stecken"],
          "Erst das Sicherheitsnetz, dann das Wachstum. Was schützt dich, wenn dein Einkommen wegfällt?",
          "Ein Notfallfonds bewahrt dich davor, Anlagen zu verkaufen oder Kredite aufzunehmen, wenn das Leben dich überrascht."),
        T("Deine Kreditkartenabrechnung kommt und du zahlst jeden Monat nur den Mindestbetrag. Was passiert?",
          ["Die Schulden sind nach ein paar Monaten weg",
           "Du zahlst viele zusätzliche Zinsen und bleibst jahrelang verschuldet",
           "Die Bank senkt deinen Zinssatz", "Nichts, es ist dasselbe wie die volle Zahlung"],
          "Die Bank verdient an jedem Betrag, den du offen lässt.",
          "Die Zinsen laufen auf den Restbetrag weiter auf. Zahle voll, wann immer du kannst."),
        T("Du erstellst ein Budget nach der beliebten 50/30/20-Regel. Wohin gehören die 20 %?",
          ["Spaß und Hobbys", "Miete", "Sparen und Schuldentilgung", "Lebensmittel"],
          "Bedürfnisse und Wünsche sind schon vergeben. Dieser Teil ist für dein zukünftiges Ich.",
          "50 % Bedürfnisse, 30 % Wünsche, 20 % Sparen/Schulden. Ein Ausgangspunkt, kein Gesetz."),
        T("Du wäschst dir vor dem Abendessen die Hände. Wie lange solltest du sie mit Seife reiben?",
          ["2 Sekunden", "Mindestens 20 Sekunden", "5 Sekunden", "Nur bis die Seife weg ist"],
          "Etwa so lange, wie du zweimal 'Happy Birthday' singst.",
          "Reibe Handflächen, Handrücken, Fingerzwischenräume und unter den Nägeln."),
        T("Du bleibst ständig bis 3 Uhr morgens wach. Wie viel Schlaf brauchen die meisten Erwachsenen tatsächlich?",
          ["4-5 Stunden", "5-6 Stunden", "7-9 Stunden", "10-12 Stunden"],
          "Weder ein Nickerchen noch Winterschlaf. Wähle die Mitte.",
          "Dauerhaft zu wenig Schlaf schadet Gedächtnis, Stimmung und Immunsystem."),
        T("Du greifst an einen heißen Pfannenstiel und verbrennst dir leicht die Hand. Was tust du zuerst?",
          ["Butter darauf geben", "Blasen aufstechen", "10-20 Minuten unter fließendem Wasser kühlen",
           "Direkt mit Eis abdecken"],
          "Denk an kühl und sanft. Nichts Fettiges, nichts Eiskaltes.",
          "Kühles (nicht eiskaltes) fließendes Wasser. Butter staut die Hitze, und Eis kann die Haut schädigen."),
        T("Deinem Freund beginnt plötzlich die Nase zu bluten. Was ist das Beste?",
          ["Den Kopf nach hinten neigen",
           "Sich nach vorn beugen und etwa 10 Minuten den weichen Teil der Nase zudrücken",
           "Sich flach auf den Rücken legen", "Ein Taschentuch so tief wie möglich hineinstopfen"],
          "Das Blut soll nicht den Rachen hinunterlaufen.",
          "Nach vorn beugen, den weichen Teil zudrücken, durch den Mund atmen. Geh zum Arzt, wenn es nicht aufhört."),
        T("Du betrittst die Küche und riechst Gas. Was solltest du tun?",
          ["Den Lichtschalter betätigen, um besser zu sehen", "Eine Kerze anzünden, um das Leck zu finden",
           "Rausgehen, Schalter und Flammen meiden und von draußen Hilfe rufen",
           "Ignorieren, der Geruch verschwindet von selbst"],
          "Funken sind der Feind. Entferne dich zuerst von der Quelle.",
          "Schon ein winziger Funke vom Schalter kann Gas entzünden. Erst raus, dann aus sicherer Entfernung anrufen."),
        T("Es brennt und der Raum füllt sich mit Rauch. Wie solltest du dich bewegen?",
          ["Aufrecht stehen und rennen", "Tief bleiben, wo die Luft klarer ist",
           "Die Luft anhalten und durch den dichtesten Rauch gehen", "Sich in einem Schrank verstecken"],
          "Hitze steigt auf, und Rauch auch.",
          "Rauch und heiße Gase steigen nach oben, daher ist die sauberste Luft nahe am Boden."),
        T("Du weißt nicht mehr, wann du deinen Rauchmelder zuletzt getestet hast. Wie oft solltest du das tun?",
          ["Einmal im Jahr", "Alle 5 Jahre", "Monatlich", "Nie, die sind automatisch"],
          "Ein Melder mit leerer Batterie schützt niemanden. Denk an 'oft'.",
          "Monatlich testen, Batterien bei Bedarf wechseln und das ganze Gerät etwa alle 10 Jahre ersetzen."),
        T("Du kochst Hähnchen für Gäste. Bei welcher Kerntemperatur ist es sicher?",
          ["50°C / 120°F", "60°C / 140°F", "74°C / 165°F", "100°C / 212°F"],
          "Heißer als ein heißes Bad, aber weit unter kochendem Wasser.",
          "Benutze ein Fleischthermometer am dicksten Teil. Die Farbe allein ist kein verlässlicher Hinweis."),
        T("Die Party ist vorbei und die Reste stehen auf der Arbeitsplatte. Wie lange ist gekochtes Essen draußen sicher?",
          ["Bis zu 2 Stunden", "6 Stunden", "Über Nacht", "Solange es noch gut riecht"],
          "Bakterien vermehren sich am schnellsten zwischen 'Kühlschrankkälte' und 'Ofenhitze'. Kürzer ist besser.",
          "Reste innerhalb von 2 Stunden in den Kühlschrank stellen (1 Stunde bei großer Hitze)."),
        T("Du frittierst und das Öl in der Pfanne fängt Feuer. Was tust du?",
          ["Wasser darüber schütten", "Herd ausschalten und die Pfanne mit einem Deckel abdecken",
           "Sie nach draußen tragen", "Die Flammen auspusten"],
          "Feuer braucht Sauerstoff, und Wasser auf heißem Öl ist eine Katastrophe.",
          "Mit einem Deckel ersticken und die Hitze abschalten. Niemals Wasser verwenden und nie eine brennende Pfanne tragen."),
        T("Ein 'Bankmitarbeiter' ruft an und fragt nach dem Bestätigungscode, den du gerade per SMS bekommen hast. Du solltest...",
          ["Ihn vorlesen, die klingen offiziell",
           "Ihn nie weitergeben. Auflegen und das Unternehmen selbst kontaktieren",
           "Nur die Hälfte nennen", "Ihn online posten, um zu beweisen, dass du es bist"],
          "Echte Firmen wissen bereits, wer sie sind. Sie brauchen deinen Code nicht.",
          "Echte Unternehmen brauchen nie deine Einmalcodes. Das ist eine sehr verbreitete Betrugsmasche."),
        T("Du legst Passwörter für deine Konten fest. Welcher Ansatz ist der stärkste?",
          ["Ein einfaches Passwort für alles", "Dein Geburtstag plus '123'",
           "Lange, einzigartige Passwörter in einem Passwortmanager, plus Zwei-Faktor-Authentifizierung",
           "Jedes Mal einen Buchstaben ändern"],
          "Zwei Schutzebenen schlagen eine, und wiederverwendete Passwörter sind der Feind.",
          "Wer Passwörter wiederverwendet, riskiert, dass ein einziges Datenleck alle Konten öffnet."),
        T("Eine E-Mail schreit 'Konto wird geschlossen! Klicke sofort auf diesen Link!' Was ist dein bester Schritt?",
          ["Schnell klicken, bevor es zu spät ist",
           "Den Link nicht benutzen. Direkt die offizielle Seite aufrufen oder das Unternehmen kontaktieren",
           "Mit deinem Passwort antworten, um dich zu verifizieren", "An alle Freunde weiterleiten"],
          "Dringlichkeit ist ein klassischer Trick, damit du nicht nachdenkst.",
          "Phishing-Nachrichten erzeugen Panik. Öffne stattdessen selbst die offizielle App oder Seite."),
    ],
}

# Sanity checks: every language must cover every question with 4 options.
for _lang, _items in TRANS.items():
    assert len(_items) == len(QUESTIONS), f"{_lang}: expected {len(QUESTIONS)} translations"
    for _item in _items:
        assert len(_item["o"]) == 4, f"{_lang}: each question needs 4 options"
for _lang in LANGS:
    assert _lang in UI, f"Missing UI strings for {_lang}"


class FancyButton(tk.Label):
    """A label that acts like a button, so colors work on every operating system."""

    def __init__(self, parent, text, command, bg="#4338ca", hover="#6366f1", fg=TEXT,
                 font=("Helvetica", 13, "bold"), **kwargs):
        super().__init__(parent, text=text, bg=bg, fg=fg, font=font,
                         cursor="hand2", padx=14, pady=9, **kwargs)
        self.command = command
        self.normal_bg = bg
        self.hover_bg = hover
        self.normal_fg = fg
        self.enabled = True
        self.bind("<Enter>", self._enter)
        self.bind("<Leave>", self._leave)
        self.bind("<Button-1>", self._click)

    def _enter(self, _event):
        if self.enabled:
            self.config(bg=self.hover_bg)

    def _leave(self, _event):
        if self.enabled:
            self.config(bg=self.normal_bg)

    def _click(self, _event):
        if self.enabled and self.command:
            self.command()

    def set_enabled(self, enabled):
        self.enabled = enabled
        if enabled:
            self.config(bg=self.normal_bg, fg=self.normal_fg, cursor="hand2")
        else:
            self.config(bg=DIM, fg="#8b8bb5", cursor="arrow")

    def paint(self, bg, fg=TEXT):
        """Lock the button in a fixed color (used to show right/wrong answers)."""
        self.enabled = False
        self.config(bg=bg, fg=fg, cursor="arrow")


class QuizApp:
    def __init__(self, root):
        self.root = root
        root.title("Real Life Stuff You Should Know")
        root.geometry("800x800")
        root.minsize(760, 780)
        root.configure(bg=BG)

        self.container = tk.Frame(root, bg=BG)
        self.container.pack(fill="both", expand=True, padx=28, pady=16)

        self.lang = "en"
        self.timer_job = None
        self.anim_job = None
        self.fx_jobs = []
        self.screen = "start"
        root.bind("<Key>", self.on_key)
        self.show_start()

    # ---------- translator helpers ----------
    def t(self, key, **kw):
        text = UI[self.lang][key]
        return text.format(**kw) if kw else text

    def cat_name(self, category):
        return UI[self.lang]["cat"][category]

    def qt(self, q):
        """Question text (question, options, hint, tip) in the current language."""
        if self.lang == "en":
            return {"q": q["q"], "o": q["options"], "h": q["hint"], "t": q["tip"]}
        return TRANS[self.lang][q["id"]]

    def set_lang(self, code):
        self.lang = code
        if self.screen == "start":
            self.show_start()
        elif self.screen == "quiz":
            self.refresh_quiz_texts()
        elif self.screen == "results":
            self.show_results()

    def cycle_lang(self):
        i = LANG_CODES.index(self.lang)
        self.set_lang(LANG_CODES[(i + 1) % len(LANG_CODES)])

    # ---------- helpers ----------
    def stop_timer(self):
        if self.timer_job:
            self.root.after_cancel(self.timer_job)
            self.timer_job = None

    def fx(self, ms, func):
        self.fx_jobs.append(self.root.after(ms, func))

    def cancel_fx(self):
        for job in self.fx_jobs:
            self.root.after_cancel(job)
        self.fx_jobs = []

    def clear(self):
        self.stop_timer()
        self.cancel_fx()
        if self.anim_job:
            self.root.after_cancel(self.anim_job)
            self.anim_job = None
        for widget in self.container.winfo_children():
            widget.destroy()

    def rainbow(self, parent, text, size):
        frame = tk.Frame(parent, bg=BG)
        labels = []
        for ch in text:
            label = tk.Label(frame, text=ch, font=("Helvetica", size, "bold"), bg=BG)
            label.pack(side="left")
            labels.append(label)
        return frame, labels

    # ---------- confetti ----------
    def make_piece(self, canvas, x, y, vx, vy):
        size = random.randint(5, 10)
        shape = random.choice([canvas.create_rectangle, canvas.create_oval])
        item = shape(x, y, x + size, y + size, fill=random.choice(CONFETTI), outline="")
        return [item, vx, vy]

    def burst(self, canvas, cx, cy, count=90, rain=60, frames=70, on_frame=None):
        """Explode confetti from (cx, cy) and let some rain from the top."""
        pieces = []
        for _ in range(count):
            angle = random.uniform(0, 2 * math.pi)
            speed = random.uniform(4, 13)
            vx = math.cos(angle) * speed * 1.6
            vy = math.sin(angle) * speed - random.uniform(2, 6)
            pieces.append(self.make_piece(canvas, cx, cy, vx, vy))
        width = max(canvas.winfo_width(), 700)
        for _ in range(rain):
            pieces.append(self.make_piece(canvas, random.randint(0, width),
                                          random.randint(-100, 0),
                                          random.uniform(-1, 1), random.uniform(1, 3)))
        counter = [0]

        def step():
            counter[0] += 1
            for p in pieces:
                p[2] += 0.4
                canvas.move(p[0], p[1], p[2])
            if on_frame:
                on_frame(counter[0])
            if counter[0] < frames:
                self.fx(30, step)
            else:
                for p in pieces:
                    canvas.delete(p[0])

        step()

    # ---------- start screen ----------
    def show_start(self):
        self.clear()
        self.screen = "start"
        c = self.container

        tk.Label(c, text="🧠✨", font=("Helvetica", 44), bg=BG).pack(pady=(0, 0))
        self.title_labels = []
        for key in ("t1", "t2"):
            frame, labels = self.rainbow(c, self.t(key), 34)
            frame.pack()
            self.title_labels.extend(labels)
        self.title_offset = 0
        self.animate_title()

        # language picker (the translator)
        lang_row = tk.Frame(c, bg=BG)
        lang_row.pack(pady=(14, 0))
        tk.Label(lang_row, text=f"🌐 {self.t('language')}:", bg=BG, fg=MUTED,
                 font=("Helvetica", 12, "bold")).pack(side="left", padx=(0, 8))
        for code, name in LANGS.items():
            selected = code == self.lang
            btn = FancyButton(lang_row, name, lambda code=code: self.set_lang(code),
                              bg=ACCENT if selected else "#475569",
                              hover=ACCENT if selected else "#64748b",
                              fg="#111827" if selected else TEXT,
                              font=("Helvetica", 12, "bold"))
            btn.config(padx=12, pady=5)
            btn.pack(side="left", padx=3)

        chips = tk.Frame(c, bg=BG)
        chips.pack(pady=14)
        for name, (icon, _card, accent) in THEMES.items():
            tk.Label(chips, text=f"{icon} {self.cat_name(name)}", bg=accent, fg="#111827",
                     font=("Helvetica", 10, "bold"), padx=8, pady=4).pack(side="left", padx=2)

        rules = tk.Frame(c, bg=CARD, padx=22, pady=12)
        rules.pack(pady=4)
        for i in range(1, 7):
            tk.Label(rules, text=self.t(f"r{i}"), bg=CARD, fg=TEXT, font=("Helvetica", 12),
                     anchor="w", justify="left").pack(anchor="w", pady=2)

        FancyButton(c, f"{self.t('start')}  ▶", self.start_game, bg=GOOD, hover="#22c55e",
                    font=("Helvetica", 20, "bold")).pack(pady=20)

    def animate_title(self):
        for i, label in enumerate(self.title_labels):
            label.config(fg=CONFETTI[(i + self.title_offset) % len(CONFETTI)])
        self.title_offset += 1
        self.anim_job = self.root.after(160, self.animate_title)

    # ---------- game flow ----------
    def start_game(self):
        self.questions = random.sample(QUESTIONS, min(QUESTIONS_PER_GAME, len(QUESTIONS)))
        self.index = 0
        self.score = 0
        self.correct_count = 0
        self.streak = 0
        self.best_streak = 0
        self.hints_left = HINTS_PER_GAME
        self.fifty_left = FIFTY_PER_GAME
        self.build_quiz_ui()
        self.load_question()

    def build_quiz_ui(self):
        self.clear()
        self.screen = "quiz"
        c = self.container

        top = tk.Frame(c, bg=BG)
        top.pack(fill="x")
        self.score_label = tk.Label(top, fg=ACCENT, bg=BG, font=("Helvetica", 16, "bold"))
        self.score_label.pack(side="left")
        self.progress_label = tk.Label(top, fg=MUTED, bg=BG, font=("Helvetica", 13))
        self.progress_label.pack(side="right")
        self.streak_label = tk.Label(top, fg="#fb923c", bg=BG, font=("Helvetica", 15, "bold"))
        self.streak_label.pack(side="left", expand=True)

        self.timer_canvas = tk.Canvas(c, height=22, bg=DIM, highlightthickness=0)
        self.timer_canvas.pack(fill="x", pady=(10, 2))
        self.timer_bar = self.timer_canvas.create_rectangle(0, 0, 0, 22, fill=GOOD, outline="")
        self.timer_text = self.timer_canvas.create_text(0, 11, anchor="e", fill="white",
                                                        font=("Helvetica", 11, "bold"), text="")

        self.stage = tk.Canvas(c, height=120, bg=BG, highlightthickness=0)
        self.stage.pack(fill="x")

        self.card = tk.Frame(c, bg=CARD, padx=20, pady=12)
        self.card.pack(fill="x", pady=(2, 10))
        self.category_label = tk.Label(self.card, fg="#111827", font=("Helvetica", 12, "bold"),
                                       padx=12, pady=2)
        self.category_label.pack()
        self.question_label = tk.Label(self.card, fg=TEXT, font=("Helvetica", 17, "bold"),
                                       wraplength=680, justify="center")
        self.question_label.pack(pady=(8, 0))

        self.answer_buttons = []
        for i in range(4):
            normal, hover = ANSWER_COLORS[i]
            button = FancyButton(c, "", lambda i=i: self.check(i), bg=normal, hover=hover,
                                 anchor="w", justify="left", wraplength=680)
            button.pack(fill="x", pady=3)
            self.answer_buttons.append(button)

        self.lifeline_row = tk.Frame(c, bg=BG)
        self.lifeline_row.pack(fill="x", pady=(8, 0))
        self.hint_button = FancyButton(self.lifeline_row, "", self.use_hint,
                                       bg="#b45309", hover="#d97706", font=("Helvetica", 12, "bold"))
        self.hint_button.pack(side="left", padx=(0, 8))
        self.fifty_button = FancyButton(self.lifeline_row, "", self.use_fifty,
                                        bg="#0e7490", hover="#0891b2", font=("Helvetica", 12, "bold"))
        self.fifty_button.pack(side="left")
        # translator button: cycles English -> Shqip -> Deutsch (also the L key)
        self.lang_button = FancyButton(self.lifeline_row, "", self.cycle_lang,
                                       bg="#475569", hover="#64748b", font=("Helvetica", 12, "bold"))
        self.lang_button.pack(side="right")
        self.next_button = FancyButton(self.lifeline_row, "", self.next_question,
                                       bg=GOOD, hover="#22c55e")

        self.hint_label = tk.Label(c, bg=BG, fg=ACCENT, font=("Helvetica", 13, "italic"),
                                   wraplength=720, justify="left", anchor="w")
        self.hint_label.pack(fill="x", pady=(8, 2))
        self.tip_label = tk.Label(c, bg=BG, fg=TEXT, font=("Helvetica", 12),
                                  wraplength=720, justify="left", anchor="w")
        self.tip_label.pack(fill="x")

    def stage_width(self):
        self.root.update_idletasks()
        return max(self.stage.winfo_width(), 700)

    def show_scene(self):
        self.cancel_fx()
        self.stage.delete("all")
        self.stage.create_text(self.stage_width() / 2, 60, text=self.current["scene"],
                               font=("Helvetica", 56))

    def show_message(self, title, sub, color):
        self.cancel_fx()
        self.stage.delete("all")
        cx = self.stage_width() / 2
        self.stage.create_text(cx, 48, text=title, font=("Helvetica", 32, "bold"), fill=color)
        self.stage.create_text(cx, 95, text=sub, font=("Helvetica", 14), fill=TEXT)

    def celebrate(self, gained):
        self.cancel_fx()
        self.stage.delete("all")
        cx = self.stage_width() / 2
        word = self.stage.create_text(cx, 48, text=random.choice(CHEERS),
                                      font=("Helvetica", 44, "bold"), fill=ACCENT)
        self.stage.create_text(cx, 98, text=f"+{gained} ⭐", font=("Helvetica", 16, "bold"),
                               fill=TEXT)

        def pulse(frame):
            self.stage.itemconfig(word, fill=CONFETTI[(frame // 2) % len(CONFETTI)])

        self.burst(self.stage, cx, 55, on_frame=pulse)
        self.stage.tag_raise(word)

    def load_question(self):
        q = self.questions[self.index]
        self.current = q
        self.perm = [0, 1, 2, 3]
        random.shuffle(self.perm)               # perm[display slot] = original option index
        self.correct_index = self.perm.index(q["answer"])
        self.removed = set()

        self.answered = False
        self.hint_shown = False
        self.fifty_used = False
        self.lifeline_used = False
        self.time_left = QUESTION_TIME

        for button in self.answer_buttons:
            button.set_enabled(True)
        self.next_button.pack_forget()
        self.refresh_quiz_texts()
        self.show_scene()
        self.draw_timer()
        self.timer_job = self.root.after(100, self.tick)

    def refresh_quiz_texts(self):
        """(Re)write every piece of text on the quiz screen in the current language."""
        q = self.current
        txt = self.qt(q)
        icon, card_color, accent = THEMES[q["category"]]
        self.card.config(bg=card_color)
        self.category_label.config(text=f"{icon}  {self.cat_name(q['category']).upper()}", bg=accent)
        self.question_label.config(text=txt["q"], bg=card_color)
        for i, button in enumerate(self.answer_buttons):
            if i in self.removed:
                button.config(text="")
            else:
                button.config(text=f"  {LETTERS[i]}.   {txt['o'][self.perm[i]]}")
        self.hint_label.config(text=f"💡 {txt['h']}" if self.hint_shown else "")
        self.tip_label.config(text=f"✔ {txt['t']}" if self.answered else "")
        self.next_button.config(text=f"{self.t('next')}  ➡")
        self.lang_button.config(text=f"🌐 {LANGS[self.lang]}")
        self.progress_label.config(
            text=self.t("q_of", n=self.index + 1, total=len(self.questions)))
        self.update_status()
        self.update_lifelines()

    def update_status(self):
        self.score_label.config(text=f"⭐ {self.score}")
        self.streak_label.config(
            text=f"🔥 {self.t('streak')}: {self.streak}" if self.streak >= 2 else "")

    def update_lifelines(self):
        self.hint_button.config(text=f"💡 {self.t('hint')} ({self.hints_left})")
        self.fifty_button.config(text=f"✂ {self.t('fifty')} ({self.fifty_left})")
        self.hint_button.set_enabled(
            not self.answered and self.hints_left > 0 and not self.hint_shown)
        self.fifty_button.set_enabled(
            not self.answered and self.fifty_left > 0 and not self.fifty_used)

    # ---------- timer ----------
    def tick(self):
        self.timer_job = None
        if self.answered:
            return
        self.time_left -= 0.1
        if self.time_left <= 0:
            self.time_left = 0
            self.draw_timer()
            self.time_up()
            return
        self.draw_timer()
        self.timer_job = self.root.after(100, self.tick)

    def draw_timer(self):
        width = self.timer_canvas.winfo_width()
        if width < 2:
            width = 700
        frac = max(self.time_left / QUESTION_TIME, 0)
        color = GOOD if frac > 0.5 else ("#f59e0b" if frac > 0.25 else BAD)
        x = width * frac
        self.timer_canvas.coords(self.timer_bar, 0, 0, x, 22)
        self.timer_canvas.itemconfig(self.timer_bar, fill=color)
        self.timer_canvas.coords(self.timer_text, max(x - 6, 28), 11)
        self.timer_canvas.itemconfig(self.timer_text, text=str(math.ceil(self.time_left)))

    # ---------- lifelines ----------
    def use_hint(self):
        if self.answered or self.hint_shown or self.hints_left <= 0:
            return
        self.hints_left -= 1
        self.hint_shown = True
        self.lifeline_used = True
        self.hint_label.config(text=f"💡 {self.qt(self.current)['h']}")
        self.update_lifelines()

    def use_fifty(self):
        if self.answered or self.fifty_used or self.fifty_left <= 0:
            return
        self.fifty_left -= 1
        self.fifty_used = True
        self.lifeline_used = True
        wrong = [i for i in range(4) if i != self.correct_index]
        self.removed = set(random.sample(wrong, 2))
        for i in self.removed:
            self.answer_buttons[i].config(text="")
            self.answer_buttons[i].set_enabled(False)
        self.update_lifelines()

    # ---------- answering ----------
    def check(self, i):
        if self.answered or i in self.removed:
            return
        self.answered = True
        self.stop_timer()
        if i == self.correct_index:
            base = 50 if self.lifeline_used else 100
            speed = int(self.time_left / QUESTION_TIME * 50)
            self.streak += 1
            bonus = min(self.streak - 1, 5) * 20
            gained = base + speed + bonus
            self.score += gained
            self.correct_count += 1
            self.best_streak = max(self.best_streak, self.streak)
            self.celebrate(gained)
        else:
            self.streak = 0
            self.show_message(self.t("wrong"), self.t("wrong_sub"), BAD)
        self.finish_question(i)

    def time_up(self):
        self.answered = True
        self.stop_timer()
        self.streak = 0
        self.show_message(self.t("timeup"), self.t("timeup_sub"), "#f59e0b")
        self.finish_question(None)

    def finish_question(self, picked):
        for i, button in enumerate(self.answer_buttons):
            if i == self.correct_index:
                button.paint(GOOD)
            elif i == picked:
                button.paint(BAD)
            else:
                button.set_enabled(False)
        self.tip_label.config(text=f"✔ {self.qt(self.current)['t']}")
        self.next_button.pack(side="right", padx=(0, 8))
        self.update_status()
        self.update_lifelines()

    def next_question(self):
        if not self.answered:
            return
        self.index += 1
        if self.index >= len(self.questions):
            self.show_results()
        else:
            self.load_question()

    # ---------- results ----------
    def show_results(self):
        self.clear()
        self.screen = "results"
        c = self.container

        canvas = tk.Canvas(c, height=170, bg=BG, highlightthickness=0)
        canvas.pack(fill="x")
        cx = max(self.root.winfo_width() - 56, 700) / 2
        canvas.create_text(cx, 60, text="🏆", font=("Helvetica", 64))
        canvas.create_text(cx, 140, text=self.t("final"), font=("Helvetica", 30, "bold"),
                           fill=ACCENT)

        total = len(self.questions)
        pct = self.correct_count / total if total else 0
        if pct >= 0.8:
            rating = self.t("rate_hi")
        elif pct >= 0.5:
            rating = self.t("rate_mid")
        else:
            rating = self.t("rate_lo")

        box = tk.Frame(c, bg=CARD, padx=40, pady=22)
        box.pack(pady=14)
        rows = [
            (self.t("score"), f"⭐ {self.score}"),
            (self.t("correct"), f"✔ {self.correct_count} / {total}"),
            (self.t("best"), f"🔥 {self.best_streak}"),
        ]
        for label, value in rows:
            row = tk.Frame(box, bg=CARD)
            row.pack(fill="x", pady=5)
            tk.Label(row, text=label, bg=CARD, fg=MUTED, font=("Helvetica", 15)).pack(side="left")
            tk.Label(row, text=value, bg=CARD, fg=TEXT,
                     font=("Helvetica", 17, "bold")).pack(side="right", padx=(40, 0))

        tk.Label(c, text=rating, bg=BG, fg=TEXT, font=("Helvetica", 16, "bold")).pack(pady=8)

        buttons = tk.Frame(c, bg=BG)
        buttons.pack(pady=10)
        FancyButton(buttons, f"{self.t('again')}  ▶", self.start_game, bg=GOOD, hover="#22c55e",
                    font=("Helvetica", 18, "bold")).pack(side="left", padx=6)
        FancyButton(buttons, f"🌐 {LANGS[self.lang]}", self.cycle_lang, bg="#475569",
                    hover="#64748b", font=("Helvetica", 14, "bold")).pack(side="left", padx=6)

        if pct >= 0.5:
            self.root.update_idletasks()
            self.burst(canvas, cx, 80, count=130, rain=80, frames=90)

    # ---------- keyboard ----------
    def on_key(self, event):
        key = event.keysym.lower()
        ch = (event.char or "").lower()
        go = key in ("return", "space", "kp_enter")

        if self.screen == "start":
            if go:
                self.start_game()
            elif ch in ("1", "2", "3") and int(ch) <= len(LANG_CODES):
                self.set_lang(LANG_CODES[int(ch) - 1])
            elif ch == "l":
                self.cycle_lang()
        elif self.screen == "quiz":
            if ch == "l":
                self.cycle_lang()
            elif self.answered:
                if go:
                    self.next_question()
            elif ch in ("1", "2", "3", "4"):
                self.check(int(ch) - 1)
            elif ch in ("a", "b", "c", "d"):
                self.check("abcd".index(ch))
            elif ch == "h":
                self.use_hint()
            elif ch == "f":
                self.use_fifty()
        elif self.screen == "results":
            if go:
                self.start_game()
            elif ch == "l":
                self.cycle_lang()


if __name__ == "__main__":
    root = tk.Tk()
    QuizApp(root)
    root.mainloop()
