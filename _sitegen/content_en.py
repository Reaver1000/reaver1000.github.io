MAIL = "davidbuchan1000@googlemail.com"
CV = "/assets/david-buchan-cv.pdf"

COMMON = {
    "lang": "en",
    "html_lang": "en",
    "skip": "Skip to content",
    "preview_label": "PREVIEW · not live yet",
    "nav": {
        "work": "Work",
        "about": "About",
        "live": "Live data",
        "faq": "FAQ",
        "cv": "CV",
        "hire": "Email me",
        "lang_label": "DE",
        "lang_aria": "Deutsch",
    },
    "footer": (
        "David Buchan · Erfurt, Germany · Snapshot {snapshot_date} · Data from my daily "
        "job-market sweep."
    ),
    "footer_small": "Static site, self-hosted fonts, no trackers.",
    "footer_links": [
        ["Newsletter", "https://remotenotamerica.substack.com"],
        ["GitHub", "https://github.com/Reaver1000"],
    ],
    "hero": {
        "kicker": "David Buchan · AI engineer · Erfurt, Germany",
        "h1": "I build <em>AI systems</em> and data pipelines that hold up outside the demo.",
        "lead": (
            "LLM tools, MCP servers, data pipelines and offline-first apps. More than 13 years "
            "in operations and systems, a BSc in Computing & IT, and public work you can click "
            "through. Open to full-time AI, data and automation roles, fully remote in Germany "
            "or the UK."
        ),
        "cta_cv": "Download CV",
        "cta_mail": "Email me",
        "cta_work": "See selected work",
        "note": "Open to full-time roles · fully remote in Germany or the UK",
        "hint": "Move through the field. Five verified roles from today's sweep are hidden in the noise.",
        "stats": [
            ["live_postings", "Live postings"],
            ["companies", "Companies"],
            ["sources", "Sources"],
            ["remote_share", "Advertise remote"],
            ["active_non_us", "Active outside the US"],
        ],
        "stats_note": "Snapshot {snapshot_date} · live from my daily job-market sweep",
        "mobile_label": "Today's verified shortlist",
        "sr_roles": "Roles from today's verified shortlist",
        "signal_label": "Signal",
        "view_role": "View role",
        "stale_hint": (
            "The last sweep is more than three days old, so role links are hidden here. "
            "The current verified list lives on GitHub."
        ),
        "stale_link": "Open the live shortlist",
        "stale_cta": "Today's verified shortlist",
        "role_closed": "Role closed? See today's live list",
        "checked": "checked",
        "listed": "listed",
    },
}

HOME = {
    "title": "David Buchan · AI engineer, LLM systems and data automation",
    "description": (
        "David Buchan is an AI engineer in Erfurt, Germany, building LLM tools, MCP servers, "
        "data pipelines and offline-first apps. 13+ years in operations and systems, BSc "
        "Computing & IT (2:1). Open to remote AI, data and automation roles in Germany and the UK."
    ),
    "og_title": "David Buchan · AI engineer, LLM systems and data automation",
    "og_description": (
        "I build AI systems and data pipelines that hold up outside the demo. Remote in Germany "
        "or the UK. CV, case studies and live proof."
    ),
    "work": {
        "label": "01 / Selected work",
        "h2": "Three projects that show how I work.",
        "feature": {
            "eyebrow": "Flagship · Offline-first PWA · 2026",
            "title": "NodeTrak",
            "subtitle": "Anonymous fault reporting for factory floors.",
            "body1": (
                "Operators report the small faults that never reach a maintenance record: the "
                "jam cleared by hand, the sensor that needs a reset. They can do it in a few "
                "taps with no signal. Reports queue in IndexedDB and sync when the network "
                "returns, clearing only after the server confirms receipt."
            ),
            "body2": (
                "The anonymity is structural. The logs schema has no author, device or session "
                "column, so the query that would identify a reporter cannot be written. Google "
                "sign-in is verified server-side and access is controlled by a local allow-list. "
                "Workplace templates adapt the hierarchy labels and issue types from workshop to "
                "warehouse, hospital ward, office, kitchen, data centre, lab, construction site, "
                "farm or small shop. A stock tab built for a 10,000 item catalogue lets staff "
                "count what is physically on the shelf, tied to the exact location, and lets a "
                "manager request a walk-round of one section. Counts land on the manager dashboard "
                "within seconds, with low-stock items and an order list ready to export as CSV."
            ),
            "proofs": [
                "46 Vitest tests and 5 Playwright specs",
                "At-least-once offline sync",
                "10,000 item stock catalogue, filtered in SQLite",
                "WCAG 2.2 AA, 100 Lighthouse accessibility",
                "Dockerfile and Fly.io config",
            ],
            "links": [
                ["Play the live demo", "https://reaver1000.github.io/nodetrak/"],
                ["Read the NodeTrak case study", "{url_nodetrak}"],
                ["Source on GitHub", "https://github.com/Reaver1000/nodetrak"],
            ],
            "tags": ["React 19", "TypeScript", "Express", "SQLite", "IndexedDB", "Google OAuth"],
            "shot_caption": "Manager dashboard: shelf stock, ordering list, Pareto by shelf, downtime events.",
            "alt_main": (
                "NodeTrak manager dashboard with a Pareto chart of failures by machine, issue "
                "type distribution and downtime events."
            ),
            "alt_small": "NodeTrak fault report wizard selecting an issue type while offline.",
        },
        "cases": [
            {
                "eyebrow": "Data pipeline · 2026",
                "title": "The Daily Sweep",
                "desc": (
                    "A daily pipeline that reads 1,372 employer job boards, proves each posting's "
                    "region, filters what is still open and publishes a verified shortlist, a "
                    "dashboard and a newsletter. {tracked_urls} URLs tracked across {snapshots} "
                    "snapshots."
                ),
                "meta": "{live_postings} live postings · {companies} companies · {sources} sources",
                "links": [
                    ["Read the case study", "{url_sweep}"],
                    ["Newsletter", "https://remotenotamerica.substack.com"],
                ],
            },
            {
                "eyebrow": "MCP server · 2026",
                "title": "Job Market MCP",
                "desc": (
                    "A Claude skill and Model Context Protocol server that gives an AI assistant "
                    "eight tools over the same daily dataset: live counts, remote share, ghost "
                    "jobs, company histories, junior experience bars and pay transparency."
                ),
                "meta": "8 tools · one daily snapshot · read-only",
                "links": [
                    ["Read the case study", "{url_mcp}"],
                    ["Source on GitHub", "https://github.com/Reaver1000/job-market-mcp"],
                ],
            },
        ],
        "more_label": "More work",
        "more": [
            {
                "title": "LLM Contract",
                "desc": "Schema-first structured extraction from LLM APIs, with feedback retries and a CI-safe eval harness.",
                "tags": ["LLM APIs", "JSON Schema", "CI"],
                "links": [["Source", "https://github.com/Reaver1000/llm-contract"]],
            },
            {
                "title": "SQL Query Playground",
                "desc": "55 tested SQL templates over DuckDB and 115 tests, bundled with an in-browser DuckDB WebAssembly demo.",
                "tags": ["DuckDB", "WASM", "Streamlit"],
                "links": [
                    ["Source", "https://github.com/Reaver1000/sql-query-builder"],
                ],
            },
            {
                "title": "Remote Job Engine",
                "desc": "The 14-step job discovery pipeline over nine sources that started this work, with LLM scoring and remote-status checks against employer records.",
                "tags": ["Python", "LLMs", "Playwright"],
                "links": [["Source", "https://github.com/Reaver1000/remote-job-engine"]],
            },
            {
                "title": "Trade State Classifier",
                "desc": "A fine-tuned YOLO26n-cls vision model trained with a Whisper plus VLM labelling flywheel.",
                "tags": ["PyTorch", "ONNX", "Vision"],
                "links": [],
            },
        ],
        "github_cta": ["More repositories on GitHub", "https://github.com/Reaver1000"],
    },
    "about": {
        "label": "02 / About me",
        "h2": "I came to computing through operations.",
        "p1": (
            "I spent more than 13 years in operations and systems before moving into computing "
            "full time: five years at Lloyds Banking Group in customer service and call quality "
            "analysis under compliance, risk and fraud controls, two years as a Windows system "
            "administrator, eight years at Deutsche Post, and I currently work in automated "
            "print production at Amazon."
        ),
        "p2": (
            "I studied for a BSc (Hons) Computing & IT at the Open University while working full "
            "time, awarded in 2026 with Upper Second-class Honours (2:1). I have not held a "
            "professional AI or software engineering title yet. That is the step I am asking for."
        ),
        "facts": [
            ["Based in", "Erfurt, Germany"],
            ["Citizenship", "UK citizen, UK-remote possible"],
            ["Languages", "English native, German C1 spoken"],
            ["Degree", "BSc (Hons) Computing & IT, Open University, 2026 (2:1)"],
            ["Experience", "13+ years in operations and systems"],
        ],
        "cta": "More about me, my experience and how I work",
        "cta_href": "{url_about}",
    },
    "skills": {
        "label": "03 / What I bring to a team",
        "h2": "Skills with evidence behind them.",
        "intro": (
            "I work where messy operational reality meets software. That means I test what I "
            "ship, check data against the real source, and only claim what I can point to."
        ),
        "groups": [
            {
                "title": "AI and LLM systems",
                "body": (
                    "LLM API integration across OpenAI, Anthropic and Gemini. Structured "
                    "extraction with schema contracts and eval harnesses. MCP servers, Claude "
                    "skills, classification and summarisation pipelines. Fine-tuned vision model "
                    "trained with a VLM-assisted labelling loop."
                ),
            },
            {
                "title": "Data engineering and analysis",
                "body": (
                    "Python, pandas and SQL across PostgreSQL, DuckDB and SQLite. Tested ETL "
                    "pipelines with schema mapping, deduplication and validation. Region and "
                    "source proofs that drop unprovable rows. Reporting on pay, ghost jobs and "
                    "experience bars."
                ),
            },
            {
                "title": "Full-stack applications",
                "body": (
                    "React 19, TypeScript, Node and Express. REST APIs, SQLite, IndexedDB and "
                    "offline-first PWAs with at-least-once sync. Google OAuth with server-side "
                    "token verification, role-based access and server-side sessions. WCAG 2.2 AA "
                    "and keyboard plus screen-reader testing."
                ),
            },
            {
                "title": "Automation and reliability",
                "body": (
                    "Production n8n workflows, where the alert monitor has run 1,892 times at "
                    "99.7% success. Playwright, Vitest and Supertest with GitHub Actions CI. "
                    "Docker and Linux. Years of high-throughput operations taught me to diagnose "
                    "under time pressure and measure what changed."
                ),
            },
        ],
    },
    "live": {
        "label": "04 / Live from the daily sweep",
        "h2": "A live instrument I built for my own job search.",
        "intro": (
            "Every day I sweep 1,372 employer job boards and a dozen sources, prove each "
            "posting's region and publish what survives. It is how I look for work, and it is a "
            "running test of the same ingestion, validation and publishing skills I would use on "
            "your data."
        ),
        "receipts": [
            {"value": "{pct_pay_disclosed}", "label": "disclose pay",
             "note": "{ads_scanned} live ads scanned"},
            {"value": "{pct_junior_no_bar}", "label": "of junior ads state no years bar",
             "note": "{junior_ads} junior-titled ads checked"},
            {"value": "{pct_60_plus}", "label": "have been open 60+ days",
             "note": "{count_60_plus} of {live_postings} live postings"},
            {"value": "{pct_90_plus}", "label": "are 90+ days old",
             "note": "{count_90_plus} ghost-age postings"},
        ],
        "links": [
            ["Read the case study", "{url_sweep}"],
            ["Newsletter", "https://remotenotamerica.substack.com"],
        ],
        "foot": "Email me if you would like the SQL behind any number.",
    },
    "faq": {
        "label": "05 / Questions",
        "h2": "The questions I get asked most.",
        "items": [
            ["Who is David Buchan?",
             "David Buchan is an AI engineer based in Erfurt, Germany. He builds LLM tooling, "
             "MCP servers, offline-first web apps and data pipelines, and publishes a daily "
             "job-market dataset that tracked {live_postings} live postings on {snapshot_date}. "
             "He holds a BSc (Hons) in Computing & IT from the Open University (2026, 2:1) and "
             "has more than 13 years of operations and systems experience."],
            ["What roles is David Buchan looking for?",
             "AI engineer, automation engineer, data engineer or analyst, LLM application and "
             "forward-deployed roles at junior to mid-level. He is looking for his first "
             "professional AI or software title, fully remote in Germany or the UK."],
            ["Is David Buchan available for remote work in Germany and the UK?",
             "Yes. He lives in Erfurt, Germany, holds UK citizenship and has UK-remote "
             "eligibility. English is his native language and his German is C1 spoken. He is "
             "open to fully remote roles in both countries."],
            ["What has David Buchan built with LLMs and MCP?",
             "Job Market MCP is a Claude skill and MCP server with eight tools over his daily "
             "job-market dataset. LLM Contract is a schema-first structured extraction library "
             "with feedback retries and a CI-safe eval harness. He also built LLM classification "
             "and summarisation pipelines and production n8n workflow templates."],
            ["What is the daily job-market sweep?",
             "A pipeline that scans 1,372 employer boards and {sources} sources a day, proves "
             "each posting's region, deduplicates the results and publishes a snapshot. The "
             "{snapshot_date} snapshot held {live_postings} live postings from {companies} "
             "companies, with {tracked_urls} unique URLs tracked across {snapshots} snapshots. "
             "Outputs feed a static dashboard, the newsletter and the Job Market MCP server."],
            ["What is NodeTrak?",
             "NodeTrak is an offline-first progressive web app for anonymous fault reporting on "
             "factory floors, built with React 19, TypeScript, Express and SQLite. Reports queue "
             "in IndexedDB, sync when the connection returns, and carry no author, device or "
             "session column, so a report cannot be attributed to its reporter. It meets WCAG "
             "2.2 AA and comes with 46 Vitest tests and 5 Playwright specs. A stock tab for small "
             "shops holds a 10,000 item catalogue with shelf locations and inline counts. Managers "
             "can request a walk-round of one section; staff counts and low-stock items appear on "
             "the dashboard within seconds, and JSON plus CSV exports feed an order list. A "
             "quantity is the last time someone looked at that shelf, not a live till feed."],
            ["What is David Buchan's degree and background?",
             "He holds a BSc (Hons) Computing & IT from the Open University, awarded in 2026 "
             "with Upper Second-class Honours (2:1). Before moving into computing he spent more "
             "than 13 years in operations and systems, including five years at Lloyds Banking "
             "Group and roles at Deutsche Post, Mindstretchers and Amazon. He is a career "
             "changer with public shipped work."],
            ["How can I contact David Buchan?",
             "Email davidbuchan1000@googlemail.com or connect on LinkedIn at "
             "linkedin.com/in/david-a-buchan. He replies to serious enquiries within 24 hours."],
        ],
    },
    "contact": {
        "label": "06 / Contact",
        "h2": "Hiring for an AI, data or automation role?",
        "p": (
            "I am looking for my first professional role, junior to mid-level, fully remote in "
            "Germany or the UK. Tell me what you are building and I will reply within 24 hours."
        ),
        "cta": "Email me",
        "cv": "Download CV",
        "links": [
            ["LinkedIn", "https://www.linkedin.com/in/david-a-buchan/"],
            ["GitHub", "https://github.com/Reaver1000"],
            ["Substack", "https://remotenotamerica.substack.com"],
            ["dev.to", "https://dev.to/reaver1000"],
        ],
    },
}
