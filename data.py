# -*- coding: utf-8 -*-
"""Structured content for AI Video & Voice Compare.

Every price, plan limit and feature below is taken from the verified
December 2026 fact sheet in the project brief. Where a detail was not
confirmed, the copy says "Check official site" instead of guessing.
"""

LAST_UPDATED_HUMAN = "December 19, 2026"
LAST_UPDATED_ISO = "2026-12-19"

SITE_NAME = "AI Video & Voice Compare"
BASE_URL = "https://ai-video-compare.pages.dev"

# ---------------------------------------------------------------------------
# Tools — one row per tool in the "at a glance" comparison tables.
# Columns: Monthly Price | Free Plan | Watermark on Free | Commercial Rights | Best For
# ---------------------------------------------------------------------------
TOOLS = {
    "fliki": {
        "name": "Fliki",
        "monthly": "Free $0 · Standard $28/mo · Premium $88/mo",
        "free_plan": "Yes — 3 credits/mo, 720p",
        "watermark": "Yes",
        "rights": "Yes — Standard & Premium",
        "best": "Text-to-video with 2,000+ voices in 80+ languages",
    },
    "veed": {
        "name": "VEED.io",
        "monthly": "Free $0 · Creator $25/mo · Pro $45/mo",
        "free_plan": "Yes — 720p, up to 10 min",
        "watermark": "Yes",
        "rights": "Check official site",
        "best": "Browser video editing, subtitles and translations",
    },
    "pictory": {
        "name": "Pictory",
        "monthly": "Starter $29/mo ($25/mo billed yearly)",
        "free_plan": "No — 14-day trial",
        "watermark": "Yes (trial)",
        "rights": "Check official site",
        "best": "Blog posts and URLs into short videos; Getty/Storyblocks stock",
    },
    "invideo": {
        "name": "InVideo AI",
        "monthly": "Paid plans from about $20–$35/mo",
        "free_plan": "Limited free credits each week",
        "watermark": "Yes",
        "rights": "Check official site",
        "best": "Generative AI scenes plus a timeline editor",
    },
    "heygen": {
        "name": "HeyGen",
        "monthly": "Paid plans — check official site",
        "free_plan": "Yes — watermarked",
        "watermark": "Yes",
        "rights": "Check official site",
        "best": "AI presenter and avatar videos",
    },
    "synthesia": {
        "name": "Synthesia",
        "monthly": "Check official site",
        "free_plan": "Check official site",
        "watermark": "Check official site",
        "rights": "Check official site",
        "best": "Enterprise and presenter-led AI avatar video",
    },
    "clipchamp": {
        "name": "Clipchamp",
        "monthly": "Free (paid plans: check official site)",
        "free_plan": "Yes — 1080p export, no watermark",
        "watermark": "No",
        "rights": "Check official site",
        "best": "Free 1080p export without a watermark",
    },
    "kapwing": {
        "name": "Kapwing",
        "monthly": "Free $0 · Pro $24/mo ($16/mo billed yearly)",
        "free_plan": "Yes — 720p, up to 4 min",
        "watermark": "Yes",
        "rights": "Check official site",
        "best": "Online editing, subtitles and social clips",
    },
}

# ---------------------------------------------------------------------------
# Reusable pros/cons blocks
# ---------------------------------------------------------------------------
FLIKI_PROS = [
    "Real free tier: 3 credits a month to test 2,000+ voices before paying",
    "Standard at $28/mo ($21/mo billed yearly) includes 180 credits, 1080p, no watermark and commercial rights",
    "2,000+ AI voices across 80+ languages",
    "Premium adds 600 credits, videos up to 40 minutes and AI avatars",
]
FLIKI_CONS = [
    "Free plan is 720p with a watermark and only 3 credits a month",
    "Premium at $88/mo is a steep step up for occasional creators",
    "The monthly Standard price ($28) is higher than the yearly price ($21)",
]

VEED_PROS = [
    "Browser-based editing with subtitles and translations",
    "Free plan allows videos up to 10 minutes",
    "Creator is $25/mo ($12.50/mo billed yearly) for 1080p with no watermark",
    "Yearly billing halves the monthly price on both paid plans",
]
VEED_CONS = [
    "Free plan is capped at 720p with a watermark",
    "Commercial-use terms per plan: check official site",
    "No 2,000-voice text-to-video engine like Fliki's",
]

PICTORY_PROS = [
    "Turns blog posts and URLs into short videos",
    "Includes Getty and Storyblocks stock visuals",
    "Starter is $29/mo ($25/mo billed yearly)",
]
PICTORY_CONS = [
    "No ongoing free plan — only a 14-day trial",
    "Trial output carries a watermark",
    "Entry price is above Fliki Standard ($28/mo; $21/mo billed yearly)",
]

# ---------------------------------------------------------------------------
# Hub page
# ---------------------------------------------------------------------------
HUB = {
    "title": "AI Video & Voice Compare — Fliki vs VEED Pricing & Free Alternatives",
    "description": "Fliki vs VEED pricing, free plans, watermarks and alternatives — plain-English comparisons of AI video and voice tools. Last updated December 19, 2026.",
    "h1": "AI Video & Voice Compare",
    "eyebrow": "Independent tool comparisons",
    "lead": "Pricing tables, free-plan limits, watermarks and who each AI video or voice tool is really for — checked against official sites and written without hype.",
    "tldr": "Fliki and VEED are the two anchors of this site: Fliki for AI voice-led text-to-video (Free with 3 credits/mo; Standard $28/mo or $21/mo billed yearly) and VEED for browser editing (Free 720p up to 10 min; Creator $25/mo or $12.50/mo billed yearly). Every page below compares them with alternatives by price, free plan, watermark and best use.",
    "table_tools": ["fliki", "veed", "pictory", "invideo", "heygen", "synthesia", "kapwing", "clipchamp"],
    "sections": [
        ("fliki", "Fliki guides", ["fliki-pricing", "fliki-review", "fliki-alternative"]),
        ("comparisons", "Fliki vs …", ["fliki-vs-pictory", "fliki-vs-invideo-ai", "fliki-vs-heygen", "fliki-vs-synthesia", "fliki-vs-veed"]),
        ("veed", "VEED guides", ["veed-pricing", "veed-alternative"]),
        ("free", "Free alternatives", ["fliki-free-alternative", "veed-free-alternative"]),
    ],
    "how_to_read": [
        "Prices and plan limits were checked against official sites in December 2026. Where a detail is not published officially, the table says \u201cCheck official site\u201d rather than guessing.",
        "Prices are listed in US dollars and show both the monthly and the billed-yearly price whenever the provider publishes both. Plan limits change often, so confirm on the official page before paying.",
    ],
}

# ---------------------------------------------------------------------------
# The 12 article pages
# ---------------------------------------------------------------------------
PAGES = []

# 1 ------------------------------------------------------------------------
PAGES.append({
    "slug": "fliki-pricing",
    "eyebrow": "Fliki · Pricing",
    "nav": "Fliki",
    "card_title": "Fliki Pricing",
    "blurb": "What each Fliki plan includes and which one is worth paying for.",
    "title": "Fliki Pricing 2026: Free, Standard & Premium Plans Explained",
    "description": "Fliki pricing explained: Free (3 credits/mo, 720p, watermark), Standard $28/mo ($21/mo yearly, 1080p, no watermark) and Premium $88/mo with AI avatars.",
    "h1": "Fliki Pricing (2026): Free, Standard and Premium Plans Explained",
    "tldr": "Fliki's Free plan includes 3 credits a month at 720p with a watermark; Standard is $28/mo ($21/mo billed yearly) for 180 credits, 1080p and commercial rights; Premium is $88/mo for 600 credits, 40-minute videos and AI avatars.",
    "intro": "Fliki is a text-to-video and voiceover tool with 2,000+ AI voices across 80+ languages. It sells three plans — Free, Standard and Premium — and the jump from Free to Standard is the one most creators care about: it removes the watermark, raises exports to 1080p and adds commercial rights.",
    "table_tools": ["fliki", "veed", "pictory", "kapwing"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "plan_table": {
        "heading": "Fliki plans at a glance",
        "columns": ["Plan", "Monthly price", "Billed yearly", "Key limits"],
        "rows": [
            ["Free", "$0", "—", "3 credits/mo · 720p · watermark"],
            ["Standard", "$28/mo", "$21/mo", "180 credits · 1080p · no watermark · commercial rights"],
            ["Premium", "$88/mo", "Check official site", "600 credits · 40 min max per video · AI avatars"],
        ],
        "note": "Fliki advertises 2,000+ AI voices across 80+ languages. How credits convert into video minutes, and Premium's yearly price, are not listed here — check the official pricing page before you pay.",
    },
    "differences": [
        {"h": "Free is a test drive, not a workflow", "p": "The Free plan includes 3 credits a month and exports at 720p with a watermark. That is enough to hear the voices and try the editor, but not to publish a regular video."},
        {"h": "Standard is the creator plan", "p": "At $28/mo — or $21/mo billed yearly — Standard gives you 180 credits a month, 1080p exports, no watermark and commercial rights. That combination is what to price against editors such as VEED Creator at $25/mo ($12.50/mo billed yearly)."},
        {"h": "Premium is for volume, long videos and avatars", "p": "Premium is $88/mo and raises usage to 600 credits a month, allows videos up to 40 minutes and adds AI avatars. If you only need narrated short videos, Standard covers it for less than a third of the price."},
        {"h": "Yearly billing cuts the entry price by a quarter", "p": "Standard costs $21/mo when billed yearly versus $28/mo month to month — 25% less. If Fliki will be your main tool, yearly is the cheaper way in. Premium's yearly price is on the official pricing page (check official site)."},
    ],
    "pros_cons": [
        {"label": "Fliki", "pros": FLIKI_PROS, "cons": FLIKI_CONS},
    ],
    "faq": [
        {"q": "Is Fliki free?", "a": "Yes. Fliki's Free plan includes 3 credits a month and exports at 720p with a watermark."},
        {"q": "How much is Fliki Standard?", "a": "Standard is $28/mo, or $21/mo when billed yearly. It includes 180 credits a month, 1080p exports, no watermark and commercial rights."},
        {"q": "What does Fliki Premium add?", "a": "Premium is $88/mo with 600 credits a month, videos up to 40 minutes and AI avatars. For the yearly price, check the official site."},
        {"q": "Does Fliki Standard remove the watermark?", "a": "Yes. Standard includes 1080p exports with no watermark; the Free plan is watermarked."},
    ],
    "cta": [
        {"tool": "fliki", "label": "See Fliki pricing", "note": "Free: 3 credits/mo, 720p. Standard: $28/mo or $21/mo billed yearly."},
        {"tool": "veed", "label": "Compare VEED pricing", "note": "VEED Creator is $25/mo ($12.50/mo billed yearly) for 1080p with no watermark."},
    ],
    "related": ["fliki-review", "fliki-alternative", "fliki-vs-veed", "fliki-free-alternative"],
})

# 2 ------------------------------------------------------------------------
PAGES.append({
    "slug": "fliki-alternative",
    "eyebrow": "Fliki · Alternatives",
    "nav": "Fliki",
    "card_title": "Fliki Alternatives",
    "blurb": "7 alternatives compared by price, free plan and use case.",
    "title": "7 Best Fliki Alternatives in 2026 (Free & Paid Compared)",
    "description": "Compare 7 Fliki alternatives — VEED, Pictory, InVideo AI, HeyGen, Synthesia, Kapwing and Clipchamp — by price, free plan, watermark and best use.",
    "h1": "Best Fliki Alternatives in 2026 (Free and Paid Compared)",
    "tldr": "VEED is the closest all-round alternative for browser video editing and subtitles, Pictory fits blog- and URL-to-video work, InVideo AI leans on generative scenes with a timeline, and Clipchamp is the only free option here with 1080p export and no watermark.",
    "intro": "Fliki's edge is voice: 2,000+ AI voices across 80+ languages fed by a script. If you are looking for an alternative, decide first which part of Fliki is failing you — editing footage, turning written articles into video, or simply the credit system.",
    "table_tools": ["fliki", "veed", "pictory", "invideo", "heygen", "synthesia", "kapwing", "clipchamp"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "differences": [
        {"h": "VEED — the all-round browser editor", "p": "VEED covers cutting, subtitles and translation in the browser. Its Free plan exports 720p video up to 10 minutes with a watermark; Creator is $25/mo ($12.50/mo billed yearly) for 1080p and no watermark, and Pro is $45/mo ($22.50/mo billed yearly)."},
        {"h": "Pictory — blog posts and URLs into video", "p": "Pictory is built around turning articles, scripts and URLs into short videos and includes Getty and Storyblocks stock visuals. There is no ongoing free plan — only a 14-day trial with a watermark — and Starter is $29/mo ($25/mo billed yearly)."},
        {"h": "InVideo AI, HeyGen and Synthesia — generative and avatar video", "p": "InVideo AI combines generative AI scenes with a timeline editor; its free plan gives limited weekly credits with a watermark, and paid plans start around $20–$35/mo. HeyGen has a watermarked free plan and paid plans for AI presenter videos, while Synthesia focuses on enterprise and presenter-led AI avatar video."},
        {"h": "Clipchamp and Kapwing — the free end", "p": "Clipchamp is the only option in this list with free 1080p export and no watermark, though it requires a Microsoft account. Kapwing's Free plan is 720p up to 4 minutes with a watermark; Pro is $24/mo ($16/mo billed yearly)."},
    ],
    "pros_cons": [
        {"label": "Fliki", "pros": FLIKI_PROS, "cons": FLIKI_CONS},
    ],
    "cta": [
        {"tool": "fliki", "label": "Try Fliki free", "note": "Free plan: 3 credits/mo, 720p. Standard: $28/mo or $21/mo billed yearly."},
        {"tool": "veed", "label": "Visit VEED", "note": "Free: 720p up to 10 min. Creator: $25/mo ($12.50/mo billed yearly), 1080p."},
        {"tool": "pictory", "label": "Visit Pictory", "note": "Starter $29/mo ($25/mo billed yearly). 14-day trial with a watermark."},
    ],
    "related": ["fliki-vs-veed", "fliki-vs-pictory", "fliki-vs-invideo-ai", "fliki-free-alternative", "fliki-pricing"],
})

# 3 ------------------------------------------------------------------------
PAGES.append({
    "slug": "fliki-free-alternative",
    "eyebrow": "Fliki · Free alternatives",
    "nav": "Fliki",
    "card_title": "Free Fliki Alternatives",
    "blurb": "The free options and which ones stay watermark-free.",
    "title": "Free Fliki Alternatives in 2026: 6 Free Options Compared",
    "description": "Free Fliki alternatives compared: Clipchamp exports 1080p with no watermark; Fliki Free, VEED Free, Kapwing Free, InVideo AI and HeyGen free add watermarks or limits.",
    "h1": "Free Fliki Alternatives (2026): 6 Options Compared",
    "tldr": "Clipchamp is the only free option here that exports 1080p with no watermark (a Microsoft account is required); Fliki Free, VEED Free, Kapwing Free, InVideo AI's weekly credits and HeyGen Free all add a watermark or cap output.",
    "intro": "Fliki's Free plan is real but tight: 3 credits a month, 720p and a watermark. These six free options show what you actually get for $0 before paying anything.",
    "table_tools": ["fliki", "veed", "invideo", "heygen", "kapwing", "clipchamp"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "differences": [
        {"h": "Clipchamp — the one with no watermark", "p": "Clipchamp exports 1080p video for free with no watermark. The catch is that you need a Microsoft account. Paid plans: check official site."},
        {"h": "Fliki Free — 3 credits a month, 720p, watermark", "p": "Good for trying the 2,000+ voices and 80+ languages, but 3 credits a month will not carry a publishing schedule. Fliki Standard ($28/mo, $21/mo billed yearly) is the upgrade: 180 credits, 1080p, no watermark and commercial rights."},
        {"h": "VEED Free and Kapwing Free — 720p with a watermark", "p": "VEED Free allows 720p video up to 10 minutes; Kapwing Free caps output at 720p and 4 minutes. Both add a watermark. Kapwing Pro is $24/mo ($16/mo billed yearly); VEED Creator is $25/mo ($12.50/mo billed yearly) for 1080p with no watermark."},
        {"h": "InVideo AI and HeyGen Free — credits and watermarks", "p": "InVideo AI gives a limited number of free credits each week and watermarks the output; paid plans start around $20–$35/mo. HeyGen's free plan is also watermarked, with paid plans for AI presenter and avatar videos."},
    ],
    "pros_cons": [
        {"label": "Free video tools", "pros": [
            "Clipchamp gives 1080p exports with no watermark at $0 (Microsoft account required)",
            "Fliki Free and VEED Free let you test a full tool with no deadline",
            "InVideo AI refreshes limited free credits every week",
            "Kapwing Free is fine for short clips up to 4 minutes",
        ], "cons": [
            "Every free plan here except Clipchamp is watermarked",
            "Fliki, VEED and Kapwing free plans cap output at 720p",
            "Length limits: VEED Free 10 minutes, Kapwing Free 4 minutes",
            "Fliki Free's 3 credits a month is barely a test",
        ]},
    ],
    "cta": [
        {"tool": "fliki", "label": "Try Fliki free", "note": "Free plan: 3 credits/mo, 720p, watermark. Standard $28/mo ($21/mo yearly)."},
        {"tool": "clipchamp", "label": "Open Clipchamp", "note": "Free 1080p export with no watermark. Requires a Microsoft account."},
        {"tool": "veed", "label": "Try VEED free", "note": "Free: 720p up to 10 minutes, watermark."},
    ],
    "related": ["fliki-alternative", "fliki-pricing", "veed-free-alternative", "fliki-vs-veed", "fliki-review"],
})

# 4 ------------------------------------------------------------------------
PAGES.append({
    "slug": "fliki-vs-pictory",
    "eyebrow": "Comparison · Fliki vs Pictory",
    "nav": "Fliki",
    "card_title": "Fliki vs Pictory",
    "blurb": "Script-to-video voices vs blog-to-video with stock footage.",
    "title": "Fliki vs Pictory (2026): Price, Free Plan & Best Use Compared",
    "description": "Fliki vs Pictory compared: Fliki has a free plan and $28/mo Standard ($21/mo yearly) with 2,000+ voices; Pictory starts at $29/mo ($25/mo yearly) with no ongoing free plan.",
    "h1": "Fliki vs Pictory (2026): Which AI Video Maker Should You Pick?",
    "tldr": "Choose Fliki for AI voice-led videos with 2,000+ voices in 80+ languages, a free tier (3 credits/mo) and Standard at $28/mo ($21/mo billed yearly) with 1080p and commercial rights; choose Pictory if turning blog posts and URLs into videos with Getty/Storyblocks stock is your main job — Pictory has no ongoing free plan, only a 14-day watermarked trial, and starts at $29/mo ($25/mo billed yearly).",
    "intro": "Both make videos from text, but they start from different places: Fliki from a script and AI voices, Pictory from a blog post, article or URL and a stock library.",
    "table_tools": ["fliki", "pictory"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "differences": [
        {"h": "Price and free plans", "p": "Fliki has a permanent Free plan (3 credits/mo, 720p, watermark), then Standard at $28/mo ($21/mo billed yearly) with 180 credits, 1080p, no watermark and commercial rights, and Premium at $88/mo with 600 credits, 40-minute videos and AI avatars. Pictory has no ongoing free plan — only a 14-day trial with a watermark — and Starter is $29/mo ($25/mo billed yearly)."},
        {"h": "What each one is built for", "p": "Fliki turns a script into narration-led video using 2,000+ voices across 80+ languages. Pictory is built around blog posts and URLs and includes Getty and Storyblocks stock visuals, which makes it the better fit when the text already exists as an article."},
        {"h": "Watermark and output", "p": "Fliki Free exports 720p with a watermark; Standard removes the watermark and exports 1080p. Pictory's 14-day trial is watermarked — paid plan export details: check official site."},
        {"h": "Who should pick which", "p": "Creators who want voiceover-driven shorts in many languages and a free way to start → Fliki. Content teams repurposing written articles with stock footage → Pictory."},
    ],
    "pros_cons": [
        {"label": "Fliki", "pros": FLIKI_PROS, "cons": FLIKI_CONS},
        {"label": "Pictory", "pros": PICTORY_PROS, "cons": PICTORY_CONS},
    ],
    "cta": [
        {"tool": "fliki", "label": "Try Fliki free", "note": "Free plan: 3 credits/mo, 720p. Standard: $28/mo or $21/mo billed yearly."},
        {"tool": "pictory", "label": "Visit Pictory", "note": "Starter $29/mo ($25/mo billed yearly). 14-day trial with a watermark."},
    ],
    "related": ["fliki-review", "fliki-pricing", "fliki-vs-invideo-ai", "fliki-vs-veed", "fliki-alternative"],
})

# 5 ------------------------------------------------------------------------
PAGES.append({
    "slug": "fliki-vs-invideo-ai",
    "eyebrow": "Comparison · Fliki vs InVideo AI",
    "nav": "Fliki",
    "card_title": "Fliki vs InVideo AI",
    "blurb": "AI voiceovers vs generative scenes and a timeline.",
    "title": "Fliki vs InVideo AI (2026): Which AI Video Maker Is Better?",
    "description": "Fliki vs InVideo AI: Fliki offers 2,000+ voices in 80+ languages from $28/mo ($21/mo yearly); InVideo AI adds generative scenes and a timeline with weekly free credits.",
    "h1": "Fliki vs InVideo AI (2026): AI Voices vs Generative Scenes",
    "tldr": "Pick Fliki for voice-led videos, a real free tier (3 credits/mo) and clear pricing (Standard $28/mo, $21/mo billed yearly); pick InVideo AI if you want generative AI scenes with a timeline editor and can live with weekly capped free credits and watermarked output.",
    "intro": "Fliki and InVideo AI both promise \u201ctext to video\u201d, but they solve different halves of the problem: Fliki leans on narration and voices, InVideo AI on generative scenes and its timeline.",
    "table_tools": ["fliki", "invideo"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "differences": [
        {"h": "Pricing and free credits", "p": "Fliki: Free 3 credits/mo (720p, watermark); Standard $28/mo ($21/mo billed yearly) with 180 credits, 1080p, no watermark and commercial rights; Premium $88/mo with 600 credits, 40-minute videos and AI avatars. InVideo AI: limited free credits each week, watermarked, with paid plans from about $20–$35/mo."},
        {"h": "Voices vs generative scenes", "p": "Fliki's selling point is its library: 2,000+ voices across 80+ languages. InVideo AI generates AI scenes and edits them on a timeline, which gives more visual control and a different starting point from a script."},
        {"h": "Watermarks and free usage", "p": "Both watermark free output. Fliki Free is a fixed 3 credits a month; InVideo AI's free credits are limited and refresh weekly, so it can be used a little more regularly — the output is still watermarked."},
        {"h": "Best fit", "p": "Narration-heavy shorts, faceless channels and multilingual voiceovers → Fliki. Generative visuals and timeline editing → InVideo AI."},
    ],
    "pros_cons": [
        {"label": "Fliki", "pros": FLIKI_PROS, "cons": FLIKI_CONS},
        {"label": "InVideo AI", "pros": [
            "Generative AI scenes with a timeline editor",
            "Free credits refresh every week",
            "Paid plans start around $20–$35/mo",
        ], "cons": [
            "Free output is watermarked and credit-limited each week",
            "Full paid-plan feature list: check official site",
            "Less focused on voiceovers and languages than Fliki",
        ]},
    ],
    "cta": [
        {"tool": "fliki", "label": "Try Fliki free", "note": "Free plan: 3 credits/mo, 720p. Standard: $28/mo or $21/mo billed yearly."},
        {"tool": "invideo", "label": "Visit InVideo AI", "note": "Weekly free credits (watermarked). Paid plans from about $20–$35/mo."},
    ],
    "related": ["fliki-vs-pictory", "fliki-vs-veed", "fliki-review", "fliki-pricing", "fliki-alternative"],
})

# 6 ------------------------------------------------------------------------
PAGES.append({
    "slug": "fliki-vs-heygen",
    "eyebrow": "Comparison · Fliki vs HeyGen",
    "nav": "Fliki",
    "card_title": "Fliki vs HeyGen",
    "blurb": "Voice-led video vs AI presenter and avatar video.",
    "title": "Fliki vs HeyGen (2026): AI Voiceovers vs AI Avatars Compared",
    "description": "Fliki vs HeyGen: Fliki makes voice-led videos with 2,000+ voices (Standard $28/mo); HeyGen focuses on AI presenter and avatar videos with a watermarked free plan.",
    "h1": "Fliki vs HeyGen (2026): AI Voiceovers vs AI Avatars",
    "tldr": "Choose Fliki for voice-led video with 2,000+ voices in 80+ languages, a free tier (3 credits/mo, 720p) and Standard at $28/mo ($21/mo billed yearly, 1080p, commercial rights); choose HeyGen when you need an AI presenter or avatar delivering your script — HeyGen has a watermarked free plan and paid plans for avatar video (prices: check official site).",
    "intro": "Fliki makes script-to-video with AI voices; HeyGen makes AI presenter and avatar videos. They overlap on \u201cAI video\u201d, but not on the job.",
    "table_tools": ["fliki", "heygen"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "differences": [
        {"h": "What the tool is built for", "p": "Fliki is a text-to-video and voiceover tool: you write a script and it narrates with 2,000+ voices across 80+ languages. HeyGen is built around AI presenters and avatars — a digital person delivering your script to camera."},
        {"h": "Pricing transparency", "p": "Fliki publishes its prices: Free, Standard $28/mo ($21/mo billed yearly) and Premium $88/mo. HeyGen has a free plan with a watermark and paid plans for presenter and avatar videos; its prices are not covered here — check official site."},
        {"h": "Avatars: both, but differently", "p": "Fliki added AI avatars on its Premium plan ($88/mo, 600 credits, videos up to 40 minutes), while avatar video is HeyGen's core product. If avatars are the main reason you are buying, compare HeyGen's paid plans directly."},
        {"h": "Free plans", "p": "Fliki Free is 3 credits/mo at 720p with a watermark. HeyGen Free is available but watermarked as well. Neither free plan is watermark-free."},
    ],
    "pros_cons": [
        {"label": "Fliki", "pros": FLIKI_PROS, "cons": FLIKI_CONS},
        {"label": "HeyGen", "pros": [
            "Built for AI presenter and avatar videos",
            "Has a free plan to test the avatars",
            "Paid plans are aimed at avatar video production",
        ], "cons": [
            "Free plan is watermarked",
            "Published prices not covered here — check official site",
            "Not a 2,000-voice narration library like Fliki",
        ]},
    ],
    "cta": [
        {"tool": "fliki", "label": "Try Fliki free", "note": "Free plan: 3 credits/mo, 720p. Standard: $28/mo or $21/mo billed yearly."},
        {"tool": "heygen", "label": "Visit HeyGen", "note": "Free plan available (watermarked). Paid plans for AI presenter/avatar videos."},
    ],
    "related": ["fliki-vs-synthesia", "fliki-review", "fliki-pricing", "fliki-alternative", "fliki-vs-veed"],
})

# 7 ------------------------------------------------------------------------
PAGES.append({
    "slug": "fliki-vs-synthesia",
    "eyebrow": "Comparison · Fliki vs Synthesia",
    "nav": "Fliki",
    "card_title": "Fliki vs Synthesia",
    "blurb": "Creator video vs enterprise AI avatar video.",
    "title": "Fliki vs Synthesia (2026): Creator Video vs Enterprise Avatars",
    "description": "Fliki vs Synthesia: Fliki is creator-friendly with a free plan and $28/mo Standard; Synthesia focuses on enterprise and presenter AI avatar videos.",
    "h1": "Fliki vs Synthesia (2026): Creator Video vs Enterprise Avatars",
    "tldr": "Fliki is the creator-friendly pick with a free plan, Standard at $28/mo ($21/mo billed yearly) and Premium at $88/mo adding AI avatars; Synthesia focuses on enterprise and presenter-led AI avatar video, with pricing not published in our sources — check official site.",
    "intro": "Fliki and Synthesia both produce AI-avatar video, but they aim at different buyers: Fliki at individual creators and marketers with published, self-serve pricing, and Synthesia at enterprise and presenter-led training video.",
    "table_tools": ["fliki", "synthesia"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "differences": [
        {"h": "Who each one targets", "p": "Fliki is self-serve with a public Free plan (3 credits/mo, 720p, watermark) and Standard at $28/mo ($21/mo billed yearly) with 180 credits, 1080p and commercial rights. Synthesia's focus is enterprise and presenter AI avatar video; its pricing is not published in the sources we checked — check official site."},
        {"h": "Voices vs avatars", "p": "Fliki's core is 2,000+ voices in 80+ languages; AI avatars arrive with Premium ($88/mo, 600 credits, videos up to 40 minutes). Synthesia is avatar-first, aimed at presenter-led video rather than voiceovers alone."},
        {"h": "Free and low-cost entry", "p": "Fliki has a Free plan anyone can sign up for. Synthesia's free or low-cost entry is not published in our sources — check official site before assuming a free tier."},
        {"h": "Best fit", "p": "Individual creators, YouTubers and small teams that need voices and occasional avatar video → Fliki. Organizations producing presenter-style training or corporate video → look at Synthesia."},
    ],
    "pros_cons": [
        {"label": "Fliki", "pros": FLIKI_PROS, "cons": FLIKI_CONS},
        {"label": "Synthesia", "pros": [
            "Focused on enterprise and presenter-led AI avatar video",
            "Built for corporate and training-style video",
        ], "cons": [
            "Pricing and free-plan details not published in our sources — check official site",
            "Not aimed at individual creators on a small budget",
        ]},
    ],
    "cta": [
        {"tool": "fliki", "label": "Try Fliki free", "note": "Free plan: 3 credits/mo, 720p. Standard: $28/mo or $21/mo billed yearly."},
        {"tool": "synthesia", "label": "Visit Synthesia", "note": "Enterprise and presenter-led AI avatar video. Pricing: check official site."},
    ],
    "related": ["fliki-vs-heygen", "fliki-review", "fliki-pricing", "fliki-alternative", "fliki-vs-veed"],
})

# 8 ------------------------------------------------------------------------
PAGES.append({
    "slug": "fliki-vs-veed",
    "eyebrow": "Comparison · Fliki vs VEED",
    "nav": "Comparisons",
    "card_title": "Fliki vs VEED",
    "blurb": "The head-to-head: pricing, free plans and best use.",
    "title": "Fliki vs VEED (2026): Pricing, Free Plans & Best Use Compared",
    "description": "Fliki vs VEED: compare pricing, free plans, watermarks and best use — Fliki from $28/mo ($21/mo yearly), VEED Creator $25/mo ($12.50/mo yearly).",
    "h1": "Fliki vs VEED (2026): AI Voice Video vs Browser Video Editing",
    "tldr": "Pick Fliki for script-to-video with 2,000+ voices in 80+ languages — Free (3 credits/mo, 720p, watermark), Standard $28/mo or $21/mo billed yearly (180 credits, 1080p, no watermark, commercial rights), Premium $88/mo (600 credits, 40-min max, AI avatars). Pick VEED for browser editing and subtitles — Free (720p, up to 10 min, watermark), Creator $25/mo or $12.50/mo billed yearly (1080p, no watermark), Pro $45/mo or $22.50/mo yearly.",
    "intro": "Fliki and VEED are the two tools at the centre of this site. Fliki starts from a script and AI voice; VEED starts from footage and edits it in the browser.",
    "table_tools": ["fliki", "veed"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "differences": [
        {"h": "Script-to-video vs editing footage", "p": "Fliki generates narrated video from text using 2,000+ AI voices in 80+ languages. VEED is a browser editor for trimming, captioning and polishing footage you already have."},
        {"h": "Free plans", "p": "Both have a free plan with a watermark. Fliki Free: 3 credits/mo at 720p. VEED Free: 720p, videos up to 10 minutes."},
        {"h": "Paid plans and yearly billing", "p": "Fliki Standard is $28/mo or $21/mo billed yearly for 180 credits, 1080p, no watermark and commercial rights; Premium is $88/mo (600 credits, 40-minute max, AI avatars). VEED Creator is $25/mo or $12.50/mo billed yearly for 1080p and no watermark; Pro is $45/mo or $22.50/mo billed yearly."},
        {"h": "Commercial rights and unknowns", "p": "Fliki states commercial rights on Standard (and Premium). VEED's commercial-use terms were not confirmed in the sources we checked — check official site before publishing client work."},
    ],
    "pros_cons": [
        {"label": "Fliki", "pros": FLIKI_PROS, "cons": FLIKI_CONS},
        {"label": "VEED.io", "pros": VEED_PROS, "cons": VEED_CONS},
    ],
    "cta": [
        {"tool": "fliki", "label": "Try Fliki free", "note": "Free plan: 3 credits/mo, 720p. Standard: $28/mo or $21/mo billed yearly."},
        {"tool": "veed", "label": "Try VEED free", "note": "Free: 720p up to 10 minutes. Creator: $25/mo ($12.50/mo billed yearly), 1080p."},
    ],
    "related": ["fliki-pricing", "veed-pricing", "fliki-alternative", "veed-alternative", "fliki-review"],
})

# 9 ------------------------------------------------------------------------
PAGES.append({
    "slug": "fliki-review",
    "eyebrow": "Fliki · Review",
    "nav": "Fliki",
    "card_title": "Fliki Review",
    "blurb": "The honest verdict on Fliki: voices, limits and pricing.",
    "title": "Fliki Review 2026: Pricing, Pros, Cons & Who It's For",
    "description": "Fliki review 2026: 2,000+ voices in 80+ languages, a 3-credit free plan, Standard at $28/mo ($21/mo yearly) and Premium at $88/mo with AI avatars.",
    "h1": "Fliki Review (2026): Pricing, Pros, Cons and Who It's For",
    "tldr": "Fliki is a solid text-to-video and voiceover tool with 2,000+ voices in 80+ languages. The Free plan (3 credits/mo, 720p, watermark) is only a test drive; Standard ($28/mo or $21/mo billed yearly) is the plan most creators want — 180 credits, 1080p, no watermark and commercial rights — and Premium ($88/mo) adds 600 credits, 40-minute videos and AI avatars.",
    "intro": "Fliki's pitch is simple: type a script and get a narrated video in one of 80+ languages using 2,000+ AI voices. This review lays out what each plan includes and who it actually suits.",
    "table_tools": ["fliki", "veed", "pictory", "invideo"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "differences": [
        {"h": "What Fliki does well", "p": "The voice library is the main draw — 2,000+ voices in 80+ languages — and the paid plan terms are clear: Standard gives 180 credits a month, 1080p, no watermark and commercial rights for $28/mo ($21/mo billed yearly)."},
        {"h": "Where Fliki is limited", "p": "The Free plan is only 3 credits a month and exports 720p with a watermark. Premium, which adds AI avatars and videos up to 40 minutes, costs $88/mo — a big step up if avatars are not what you need."},
        {"h": "How the price compares", "p": "VEED Creator is $25/mo ($12.50/mo billed yearly) for 1080p editing with no watermark. Pictory, built around blog- and URL-to-video with Getty/Storyblocks stock, is $29/mo ($25/mo billed yearly) with no ongoing free plan. InVideo AI starts around $20–$35/mo with weekly free credits."},
        {"h": "Who it is for", "p": "Creators and marketers who want narrated, faceless short videos in one or more languages and do not want a complex timeline editor. If your job is cutting existing footage, a browser editor such as VEED fits better."},
    ],
    "pros_cons": [
        {"label": "Fliki", "pros": FLIKI_PROS, "cons": FLIKI_CONS},
    ],
    "faq": [
        {"q": "Is Fliki worth it?", "a": "If you publish voice-led videos regularly, yes: Standard at $28/mo ($21/mo billed yearly) includes 180 credits, 1080p, no watermark and commercial rights. If you only need a video now and then, the 3-credit Free plan is too small and a cheaper editing plan may suit you better."},
        {"q": "Does Fliki have a free plan?", "a": "Yes — 3 credits a month at 720p with a watermark."},
        {"q": "Can you use Fliki videos commercially?", "a": "Standard includes commercial rights; Premium sits above it with 600 credits, 40-minute videos and AI avatars."},
        {"q": "How many voices does Fliki have?", "a": "Fliki advertises 2,000+ voices in 80+ languages."},
    ],
    "cta": [
        {"tool": "fliki", "label": "Try Fliki free", "note": "Free plan: 3 credits/mo, 720p. Standard: $28/mo or $21/mo billed yearly."},
        {"tool": "veed", "label": "Compare VEED", "note": "Free: 720p up to 10 minutes. Creator: $25/mo ($12.50/mo billed yearly)."},
    ],
    "related": ["fliki-pricing", "fliki-alternative", "fliki-vs-veed", "fliki-free-alternative"],
})

# 10 -----------------------------------------------------------------------
PAGES.append({
    "slug": "veed-pricing",
    "eyebrow": "VEED · Pricing",
    "nav": "VEED",
    "card_title": "VEED Pricing",
    "blurb": "Free, Creator and Pro plans with monthly and yearly prices.",
    "title": "VEED Pricing 2026: Free, Creator & Pro Plans Explained",
    "description": "VEED pricing: Free (720p, up to 10 min, watermark), Creator $25/mo ($12.50/mo billed yearly, 1080p, no watermark) and Pro $45/mo ($22.50/mo yearly).",
    "h1": "VEED Pricing (2026): Free, Creator and Pro Plans Explained",
    "tldr": "VEED's Free plan exports 720p video up to 10 minutes with a watermark; Creator is $25/mo ($12.50/mo billed yearly) for 1080p and no watermark; Pro is $45/mo ($22.50/mo billed yearly).",
    "intro": "VEED is a browser-based video editor with subtitles and translation tools. It sells three plans — Free, Creator and Pro — and the billed-yearly price is half the monthly price on both paid tiers.",
    "table_tools": ["veed", "fliki", "kapwing", "clipchamp"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "plan_table": {
        "heading": "VEED plans at a glance",
        "columns": ["Plan", "Monthly price", "Billed yearly", "Key limits"],
        "rows": [
            ["Free", "$0", "—", "720p · up to 10 min · watermark"],
            ["Creator", "$25/mo", "$12.50/mo", "1080p · no watermark"],
            ["Pro", "$45/mo", "$22.50/mo", "Pro features: check official site"],
        ],
        "note": "VEED's Creator and Pro yearly prices are half the monthly price. Commercial-use terms per plan were not confirmed in the sources we checked — check VEED's official pricing page before paying.",
    },
    "differences": [
        {"h": "Free: 720p, 10 minutes, watermark", "p": "VEED Free is generous on length — up to 10 minutes — but the export is 720p and carries a watermark."},
        {"h": "Creator: 1080p with no watermark", "p": "Creator is $25/mo, or $12.50/mo billed yearly — half price. It removes the watermark and raises export quality to 1080p. Commercial-use terms for the plan were not confirmed in our sources — check official site."},
        {"h": "Pro: $45/mo or $22.50/mo billed yearly", "p": "Pro is $45/mo or $22.50/mo billed yearly. Pro's full feature list is not covered in the sources used for this page — check VEED's official pricing page."},
        {"h": "How it compares", "p": "Fliki Standard is $28/mo ($21/mo billed yearly) with 180 credits, 1080p, no watermark and commercial rights. Kapwing Free is 720p up to 4 minutes with a watermark (Pro $24/mo, $16/mo billed yearly). Clipchamp exports 1080p for free with no watermark (Microsoft account required)."},
    ],
    "pros_cons": [
        {"label": "VEED.io", "pros": VEED_PROS, "cons": VEED_CONS},
    ],
    "faq": [
        {"q": "Is VEED free?", "a": "Yes — the Free plan exports 720p videos up to 10 minutes with a watermark."},
        {"q": "How much is VEED Creator?", "a": "$25/mo, or $12.50/mo when billed yearly. It includes 1080p exports with no watermark."},
        {"q": "How much is VEED Pro?", "a": "$45/mo, or $22.50/mo billed yearly. Check VEED's official site for the full Pro feature list."},
        {"q": "Does the VEED free plan have a watermark?", "a": "Yes."},
    ],
    "cta": [
        {"tool": "veed", "label": "See VEED pricing", "note": "Free: 720p up to 10 min. Creator: $25/mo or $12.50/mo billed yearly."},
        {"tool": "fliki", "label": "Compare Fliki pricing", "note": "Standard: $28/mo ($21/mo billed yearly) with 1080p, no watermark and commercial rights."},
    ],
    "related": ["veed-alternative", "veed-free-alternative", "fliki-vs-veed", "fliki-pricing"],
})

# 11 -----------------------------------------------------------------------
PAGES.append({
    "slug": "veed-alternative",
    "eyebrow": "VEED · Alternatives",
    "nav": "VEED",
    "card_title": "VEED Alternatives",
    "blurb": "7 alternatives: Fliki, Clipchamp, Kapwing and more.",
    "title": "7 Best VEED Alternatives in 2026 (Free & Paid Compared)",
    "description": "Best VEED alternatives compared — Fliki, Clipchamp, Kapwing, Pictory, InVideo AI, HeyGen and Synthesia — by price, free plan and watermark.",
    "h1": "Best VEED Alternatives in 2026 (Free and Paid Compared)",
    "tldr": "Fliki is the best swap if you want AI voice-led text-to-video, Clipchamp is the standout free option with 1080p export and no watermark, Kapwing's Pro is cheaper at $24/mo ($16/mo billed yearly), and Pictory, InVideo AI, HeyGen and Synthesia cover blog-to-video, generative scenes and AI avatars.",
    "intro": "VEED is a strong browser editor, but it is not the cheapest way to get 1080p without a watermark, and it does not generate narrated video from a script. These alternatives cover both gaps.",
    "table_tools": ["veed", "fliki", "pictory", "invideo", "heygen", "synthesia", "kapwing", "clipchamp"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "differences": [
        {"h": "Fliki — when you want AI voices, not an editor", "p": "Fliki turns a script into narrated video with 2,000+ voices in 80+ languages. Free is 3 credits/mo (720p, watermark); Standard is $28/mo ($21/mo billed yearly) with 180 credits, 1080p, no watermark and commercial rights; Premium is $88/mo with 600 credits, 40-minute videos and AI avatars."},
        {"h": "Clipchamp — free 1080p, no watermark", "p": "Clipchamp exports 1080p video for free without a watermark; it only requires a Microsoft account. That alone makes it the first free option to try before paying for any editor."},
        {"h": "Kapwing — cheaper Pro, shorter free clips", "p": "Kapwing Free is 720p up to 4 minutes with a watermark; Pro is $24/mo ($16/mo billed yearly). Unlike VEED Free's 10-minute limit, Kapwing's free plan caps clips at 4 minutes."},
        {"h": "Pictory, InVideo AI and the avatar tools", "p": "Pictory turns blog posts and URLs into videos using Getty/Storyblocks stock — Starter $29/mo ($25/mo billed yearly), no ongoing free plan (14-day watermarked trial). InVideo AI combines generative scenes with a timeline (weekly limited free credits, watermarked; paid from about $20–$35/mo). HeyGen (watermarked free plan) and Synthesia (enterprise and presenter focus) are the AI avatar options."},
    ],
    "pros_cons": [
        {"label": "VEED.io", "pros": VEED_PROS, "cons": VEED_CONS},
    ],
    "cta": [
        {"tool": "veed", "label": "Try VEED free", "note": "Free: 720p up to 10 minutes. Creator: $25/mo ($12.50/mo billed yearly), 1080p."},
        {"tool": "fliki", "label": "Try Fliki free", "note": "Free plan: 3 credits/mo, 720p. Standard: $28/mo or $21/mo billed yearly."},
        {"tool": "clipchamp", "label": "Open Clipchamp", "note": "Free 1080p export with no watermark. Requires a Microsoft account."},
    ],
    "related": ["veed-pricing", "fliki-vs-veed", "veed-free-alternative", "fliki-alternative"],
})

# 12 -----------------------------------------------------------------------
PAGES.append({
    "slug": "veed-free-alternative",
    "eyebrow": "VEED · Free alternatives",
    "nav": "VEED",
    "card_title": "Free VEED Alternatives",
    "blurb": "Free editing options and their watermark rules.",
    "title": "Free VEED Alternatives in 2026: 6 Free Options Compared",
    "description": "Free VEED alternatives: Clipchamp exports 1080p with no watermark; VEED Free, Kapwing Free, Fliki Free, InVideo AI and HeyGen free all add watermarks or limits.",
    "h1": "Free VEED Alternatives (2026): 6 Options Compared",
    "tldr": "Clipchamp is the only free option here that exports 1080p with no watermark (Microsoft account required); VEED Free, Kapwing Free, Fliki Free, InVideo AI's weekly credits and HeyGen Free all add a watermark or cap output.",
    "intro": "VEED's Free plan is 720p, up to 10 minutes, with a watermark. If you want to edit without paying, here is what six free options actually include.",
    "table_tools": ["veed", "fliki", "invideo", "heygen", "kapwing", "clipchamp"],
    "table_note": "Prices are monthly unless stated. \u201cCheck official site\u201d marks details that were not confirmed for this page.",
    "differences": [
        {"h": "Clipchamp — 1080p, no watermark", "p": "Clipchamp gives free 1080p exports with no watermark; you just need a Microsoft account. Paid plans: check official site."},
        {"h": "VEED Free vs Kapwing Free", "p": "VEED Free allows up to 10 minutes at 720p with a watermark; Kapwing Free caps clips at 4 minutes, also 720p with a watermark. Kapwing Pro is $24/mo ($16/mo billed yearly); VEED Creator is $25/mo ($12.50/mo billed yearly) for 1080p and no watermark."},
        {"h": "Fliki Free — voices, but only 3 credits", "p": "Fliki Free is built for testing AI voices (2,000+ voices in 80+ languages): 3 credits a month, 720p, watermark. Fliki Standard ($28/mo, $21/mo billed yearly) gives 180 credits, 1080p, no watermark and commercial rights."},
        {"h": "InVideo AI and HeyGen Free", "p": "InVideo AI gives limited free credits each week with a watermark and paid plans from about $20–$35/mo. HeyGen's free plan is watermarked; paid plans cover AI presenter and avatar videos."},
    ],
    "pros_cons": [
        {"label": "Free video tools", "pros": [
            "Clipchamp gives 1080p exports with no watermark at $0 (Microsoft account required)",
            "VEED Free allows clips up to 10 minutes",
            "Kapwing Free and Fliki Free are useful for short tests",
            "InVideo AI and HeyGen free plans let you try AI generation without paying",
        ], "cons": [
            "Every free plan here except Clipchamp is watermarked",
            "VEED, Kapwing and Fliki free plans cap output at 720p",
            "Length limits: VEED Free 10 minutes, Kapwing Free 4 minutes",
            "Fliki Free's 3 credits a month will not cover regular publishing",
        ]},
    ],
    "cta": [
        {"tool": "veed", "label": "Try VEED free", "note": "Free: 720p up to 10 minutes, watermark."},
        {"tool": "clipchamp", "label": "Open Clipchamp", "note": "Free 1080p export with no watermark. Requires a Microsoft account."},
        {"tool": "fliki", "label": "Try Fliki free", "note": "Free plan: 3 credits/mo, 720p. Standard: $28/mo or $21/mo billed yearly."},
    ],
    "related": ["veed-alternative", "veed-pricing", "fliki-free-alternative", "fliki-vs-veed"],
})

assert len(PAGES) == 12, len(PAGES)
