MAIL = "davidbuchan1000@googlemail.com"
CV = "/assets/david-buchan-cv.pdf"

COMMON = {
    "lang": "de",
    "html_lang": "de",
    "skip": "Zum Inhalt springen",
    "preview_label": "VORSCHAU · noch nicht live",
    "nav": {
        "work": "Arbeit",
        "about": "Über mich",
        "live": "Live-Daten",
        "faq": "FAQ",
        "cv": "CV",
        "hire": "E-Mail",
        "lang_label": "EN",
        "lang_aria": "English",
    },
    "footer": (
        "David Buchan · Erfurt, Deutschland · Stand {snapshot_date} · Daten aus meinem täglichen "
        "Jobmarkt-Sweep."
    ),
    "footer_small": "Statische Seite, selbst gehostete Schriften, keine Tracker.",
    "footer_links": [
        ["Newsletter", "https://remotenotamerica.substack.com"],
        ["GitHub", "https://github.com/Reaver1000"],
    ],
    "hero": {
        "kicker": "David Buchan · KI-Ingenieur · Erfurt, Deutschland",
        "h1": "Ich baue <em>KI-Systeme</em> und Datenpipelines, die außerhalb der Demo halten.",
        "lead": (
            "LLM-Werkzeuge, MCP-Server, Datenpipelines und offline-fähige Apps. Mehr als 13 "
            "Jahre Erfahrung in Operations und Systemen, ein BSc in Computing & IT und "
            "öffentliche Projekte, die Sie anklicken können. Offen für Vollzeitstellen in KI, "
            "Data und Automation, vollständig remote in Deutschland oder Großbritannien."
        ),
        "cta_cv": "CV herunterladen",
        "cta_mail": "E-Mail schreiben",
        "cta_work": "Ausgewählte Arbeiten ansehen",
        "note": "Offen für Vollzeitstellen · vollständig remote in Deutschland oder Großbritannien",
        "hint": (
            "Bewege dich durch das Feld. Fünf geprüfte Stellen aus dem heutigen Sweep "
            "verstecken sich im Rauschen."
        ),
        "stats": [
            ["live_postings", "Live-Stellen"],
            ["companies", "Unternehmen"],
            ["sources", "Quellen"],
            ["remote_share", "Remote-Anteil"],
            ["active_non_us", "Aktiv außerhalb der USA"],
        ],
        "stats_note": "Stand {snapshot_date} · live aus meinem täglichen Jobmarkt-Sweep",
        "mobile_label": "Heutige geprüfte Auswahl",
        "sr_roles": "Stellen aus der heutigen geprüften Auswahl",
        "signal_label": "Signal",
        "view_role": "Zur Stelle",
        "stale_hint": (
            "Der letzte Sweep ist älter als drei Tage, deshalb sind Stellen-Links hier "
            "ausgeblendet. Die aktuelle geprüfte Liste liegt auf GitHub."
        ),
        "stale_link": "Zur aktuellen Liste",
        "stale_cta": "Heutige geprüfte Auswahl",
        "role_closed": "Stelle geschlossen? Zur heutigen Live-Liste",
        "checked": "geprüft",
        "listed": "gelistet",
    },
}

HOME = {
    "title": "David Buchan · KI-Ingenieur für LLM-Systeme und Datenautomatisierung",
    "description": (
        "David Buchan ist KI-Ingenieur in Erfurt und baut LLM-Werkzeuge, MCP-Server, "
        "Datenpipelines und offline-fähige Apps. Über 13 Jahre Erfahrung in Operations und "
        "Systemen, BSc (Hons) Computing & IT (2:1). Offen für Remote-Rollen in KI, Data und "
        "Automation in Deutschland und Großbritannien."
    ),
    "og_title": "David Buchan · KI-Ingenieur für LLM-Systeme und Datenautomatisierung",
    "og_description": (
        "Ich baue KI-Systeme und Datenpipelines, die außerhalb der Demo halten. Remote in "
        "Deutschland oder Großbritannien. CV, Fallstudien und Live-Nachweise."
    ),
    "work": {
        "label": "01 / Ausgewählte Arbeiten",
        "h2": "Drei Projekte, die zeigen, wie ich arbeite.",
        "feature": {
            "eyebrow": "Flaggschiff · Offline-first PWA · 2026",
            "title": "NodeTrak",
            "subtitle": "Anonyme Störungsmeldungen für die Fabrikhalle.",
            "body1": (
                "Bediener melden die kleinen Fehler, die nie in einem Wartungsprotokoll landen: "
                "den Stau, der von Hand gelöst wird, den Sensor, der zurückgesetzt werden muss. "
                "Das geht in wenigen Schritten, auch ohne Netz. Meldungen warten in IndexedDB "
                "und synchronisieren, sobald die Verbindung zurück ist; gelöscht wird erst "
                "nach Bestätigung durch den Server."
            ),
            "body2": (
                "Die Anonymität ist strukturell. Das Schema der Logs hat keine Spalte für "
                "Verfasser, Gerät oder Sitzung, also lässt sich die Abfrage, die eine Person "
                "identifizieren würde, gar nicht schreiben. Die Google-Anmeldung wird "
                "serverseitig geprüft, der Zugriff läuft über eine lokale Allowlist. Vorlagen "
                "für den Arbeitsort passen die Bezeichnungen der Ebenen und die Störungsarten "
                "an, von Werkstatt über Lager, Krankenhausstation, Büro, Küche, Rechenzentrum "
                "und Labor bis zur Baustelle, Farm oder zum kleinen Laden. Ein Bestands-Tab für "
                "einen Katalog mit 10.000 Artikeln lässt Mitarbeitende zählen, was im Regal steht, "
                "mit genauer Stelle, und Manager einen Rundgang für einen Abschnitt anfragen. Die "
                "Zahlen erscheinen innerhalb von Sekunden im Dashboard, zusammen mit Artikeln "
                "unter Meldebestand und einer Bestellliste als CSV-Export."
            ),
            "proofs": [
                "46 Vitest-Tests und 5 Playwright-Specs",
                "Offline-Sync mit At-least-once-Zustellung",
                "10.000 Artikel im Bestands-Katalog, in SQLite gefiltert",
                "WCAG 2.2 AA, 100 Punkte Lighthouse-Barrierefreiheit",
                "Dockerfile und Fly.io-Konfiguration",
            ],
            "links": [
                ["Live-Demo spielen", "https://reaver1000.github.io/nodetrak/"],
                ["NodeTrak-Fallstudie lesen", "{url_nodetrak}"],
                ["Quellcode auf GitHub", "https://github.com/Reaver1000/nodetrak"],
            ],
            "tags": ["React 19", "TypeScript", "Express", "SQLite", "IndexedDB", "Google OAuth"],
            "shot_caption": "Manager-Dashboard: Regalbestand, Bestellliste, Pareto nach Regal, Ausfallereignisse.",
            "alt_main": (
                "NodeTrak-Manager-Dashboard mit Pareto-Diagramm der Ausfälle nach Maschine, "
                "Verteilung der Störungsarten und Ausfallereignissen."
            ),
            "alt_small": "NodeTrak-Meldeassistent bei der Auswahl einer Störungsart ohne Netz.",
        },
        "cases": [
            {
                "eyebrow": "Datenpipeline · 2026",
                "title": "The Daily Sweep",
                "desc": (
                    "Eine tägliche Pipeline, die 1.372 Arbeitgeber-Jobbörsen liest, die Region "
                    "jeder Stelle belegt, noch offene Rollen filtert und eine geprüfte Auswahl, "
                    "ein Dashboard und einen Newsletter veröffentlicht. {tracked_urls} URLs über "
                    "{snapshots} Snapshots verfolgt."
                ),
                "meta": "{live_postings} Live-Stellen · {companies} Unternehmen · {sources} Quellen",
                "links": [
                    ["Fallstudie lesen", "{url_sweep}"],
                    ["Newsletter", "https://remotenotamerica.substack.com"],
                ],
            },
            {
                "eyebrow": "MCP-Server · 2026",
                "title": "Job Market MCP",
                "desc": (
                    "Ein Claude-Skill und Model Context Protocol Server, der einem KI-Assistenten "
                    "acht Werkzeuge über denselben täglichen Datensatz gibt: Live-Zahlen, "
                    "Remote-Anteil, Ghost-Jobs, Firmenhistorien, Erfahrungsgrenzen bei "
                    "Junior-Stellen und Gehaltstransparenz."
                ),
                "meta": "8 Werkzeuge · ein täglicher Snapshot · read-only",
                "links": [
                    ["Fallstudie lesen", "{url_mcp}"],
                    ["Quellcode auf GitHub", "https://github.com/Reaver1000/job-market-mcp"],
                ],
            },
        ],
        "more_label": "Weitere Arbeiten",
        "more": [
            {
                "title": "LLM Contract",
                "desc": "Schema-first strukturierte Extraktion aus LLM-APIs, mit Feedback-Retries und CI-tauglicher Eval-Harness.",
                "tags": ["LLM APIs", "JSON Schema", "CI"],
                "links": [["Quellcode", "https://github.com/Reaver1000/llm-contract"]],
            },
            {
                "title": "SQL Query Playground",
                "desc": "55 getestete SQL-Vorlagen über DuckDB und 115 Tests, mit einer DuckDB-WebAssembly-Demo, die im Browser läuft.",
                "tags": ["DuckDB", "WASM", "Streamlit"],
                "links": [
                    ["Quellcode", "https://github.com/Reaver1000/sql-query-builder"],
                ],
            },
            {
                "title": "Remote Job Engine",
                "desc": "Die 14-Schritte-Pipeline über neun Quellen, mit der alles begann, mit LLM-Bewertung und Remote-Prüfung gegen Arbeitgeberdaten.",
                "tags": ["Python", "LLMs", "Playwright"],
                "links": [["Quellcode", "https://github.com/Reaver1000/remote-job-engine"]],
            },
            {
                "title": "Trade State Classifier",
                "desc": "Ein feinjustiertes YOLO26n-cls-Vision-Modell, trainiert mit einem Whisper-plus-VLM-Labelling-Flywheel.",
                "tags": ["PyTorch", "ONNX", "Vision"],
                "links": [],
            },
        ],
        "github_cta": ["Weitere Repositories auf GitHub", "https://github.com/Reaver1000"],
    },
    "about": {
        "label": "02 / Über mich",
        "h2": "Ich kam über die Operations zur Programmierung.",
        "p1": (
            "Mehr als 13 Jahre habe ich in Operations und Systemen gearbeitet, bevor ich "
            "hauptberuflich in die Informatik wechselte: fünf Jahre bei der Lloyds Banking Group "
            "in Kundenservice und Call-Qualitätsanalyse unter Compliance-, Risiko- und "
            "Betrugskontrollen, zwei Jahre als Windows-Systemadministrator, acht Jahre bei der "
            "Deutschen Post, aktuell in der automatisierten Druckproduktion bei Amazon."
        ),
        "p2": (
            "Während der Vollzeitarbeit habe ich an der Open University einen BSc (Hons) "
            "Computing & IT studiert, 2026 mit Upper Second-class Honours (2:1) abgeschlossen. "
            "Eine professionelle KI- oder Software-Stelle hatte ich noch nicht. Genau das ist "
            "der nächste Schritt."
        ),
        "facts": [
            ["Standort", "Erfurt, Deutschland"],
            ["Staatsbürgerschaft", "UK-Bürger, UK-Remote möglich"],
            ["Sprachen", "Englisch als Muttersprache, Deutsch C1 gesprochen"],
            ["Abschluss", "BSc (Hons) Computing & IT, Open University, 2026 (2:1)"],
            ["Erfahrung", "13+ Jahre Operations und Systeme"],
        ],
        "cta": "Mehr über mich, meinen Werdegang und meine Arbeitsweise",
        "cta_href": "{url_about}",
    },
    "skills": {
        "label": "03 / Was ich ins Team bringe",
        "h2": "Fähigkeiten mit Belegen dahinter.",
        "intro": (
            "Ich arbeite dort, wo ungeordnete operative Realität auf Software trifft. Das "
            "bedeutet: Ich teste, was ich ausliefere, prüfe Daten gegen die Quelle und behaupte "
            "nur, was ich belegen kann."
        ),
        "groups": [
            {
                "title": "KI und LLM-Systeme",
                "body": (
                    "LLM-API-Integration mit OpenAI, Anthropic und Gemini. Strukturierte "
                    "Extraktion mit Schema-Verträgen und Eval-Harness. MCP-Server, Claude-Skills, "
                    "Klassifizierungs- und Zusammenfassungs-Pipelines. Feinjustiertes "
                    "Vision-Modell, trainiert mit einem VLM-gestützten Labeling-Loop."
                ),
            },
            {
                "title": "Data Engineering und Analyse",
                "body": (
                    "Python, pandas und SQL in PostgreSQL, DuckDB und SQLite. Getestete "
                    "ETL-Pipelines mit Schema-Mapping, Deduplizierung und Validierung. "
                    "Länder- und Quellennachweise, die unbelegte Zeilen verwerfen. Reporting zu "
                    "Gehalt, Ghost-Jobs und Erfahrungsgrenzen."
                ),
            },
            {
                "title": "Full-Stack-Anwendungen",
                "body": (
                    "React 19, TypeScript, Node und Express. REST-APIs, SQLite, IndexedDB und "
                    "offline-first PWAs mit At-least-once-Sync. Google OAuth mit serverseitiger "
                    "Token-Prüfung, rollenbasierter Zugriff und serverseitige Sitzungen. WCAG 2.2 "
                    "AA sowie Tastatur- und Screenreader-Tests."
                ),
            },
            {
                "title": "Automation und Zuverlässigkeit",
                "body": (
                    "n8n-Workflows im Produktiveinsatz; der Alert-Monitor lief 1.892 Mal mit "
                    "99,7 % Erfolg. Playwright, Vitest und Supertest mit GitHub-Actions-CI. "
                    "Docker und Linux. Jahre in Hochdurchsatz-Operations haben mir beigebracht, "
                    "unter Zeitdruck zu diagnostizieren und Veränderungen zu messen."
                ),
            },
        ],
    },
    "live": {
        "label": "04 / Live aus dem täglichen Sweep",
        "h2": "Ein Live-Instrument, das ich für meine eigene Jobsuche gebaut habe.",
        "intro": (
            "Jeden Tag durchsuche ich 1.372 Arbeitgeber-Jobbörsen und ein Dutzend Quellen, "
            "belege die Region jeder Stelle und veröffentliche, was übrig bleibt. So suche ich "
            "selbst nach Arbeit, und zugleich ist es ein laufender Test derselben Fähigkeiten in "
            "Ingestion, Validierung und Publishing, die ich auf Ihre Daten anwenden würde."
        ),
        "receipts": [
            {"value": "{pct_pay_disclosed}", "label": "nennen ein Gehalt",
             "note": "{ads_scanned} Live-Anzeigen geprüft"},
            {"value": "{pct_junior_no_bar}", "label": "der Junior-Anzeigen nennen keine Jahresgrenze",
             "note": "{junior_ads} Junior-Anzeigen geprüft"},
            {"value": "{pct_60_plus}", "label": "sind seit 60+ Tagen online",
             "note": "{count_60_plus} von {live_postings} Live-Stellen"},
            {"value": "{pct_90_plus}", "label": "sind 90+ Tage alt",
             "note": "{count_90_plus} Ghost-Postings"},
        ],
        "links": [
            ["Fallstudie lesen", "{url_sweep}"],
            ["Newsletter", "https://remotenotamerica.substack.com"],
        ],
        "foot": "Schreiben Sie mir, wenn Sie das SQL hinter einer Zahl sehen möchten.",
    },
    "faq": {
        "label": "05 / Fragen",
        "h2": "Die Fragen, die mir am häufigsten gestellt werden.",
        "items": [
            ["Wer ist David Buchan?",
             "David Buchan ist KI-Ingenieur in Erfurt. Er baut LLM-Werkzeuge, MCP-Server, "
             "offline-fähige Web-Apps und Datenpipelines und veröffentlicht einen täglichen "
             "Jobmarkt-Datensatz, der am {snapshot_date} {live_postings} Live-Stellen umfasste. "
             "Er hat einen BSc (Hons) in Computing & IT der Open University (2026, 2:1) und mehr "
             "als 13 Jahre Erfahrung in Operations und Systemen."],
            ["Welche Rollen sucht David Buchan?",
             "Rollen als AI Engineer, Automatisierungsingenieur, Data Engineer oder Analyst, im "
             "Bereich LLM-Anwendungen und als Forward-Deployed Engineer, von Junior bis Mid-Level. "
             "Er sucht seine erste feste KI- oder Software-Stelle, vollständig remote in "
             "Deutschland oder Großbritannien."],
            ["Ist David Buchan für Remote-Arbeit in Deutschland und Großbritannien verfügbar?",
             "Ja. Er lebt in Erfurt, ist UK-Bürger und kann aus dem UK remote arbeiten. Englisch "
             "ist seine Muttersprache, Deutsch spricht er auf C1-Niveau. Er ist offen für "
             "vollständig remote Stellen in beiden Ländern."],
            ["Was hat David Buchan mit LLMs und MCP gebaut?",
             "Job Market MCP ist ein Claude-Skill und MCP-Server mit acht Werkzeugen über seinen "
             "täglichen Jobmarkt-Datensatz. LLM Contract ist eine Bibliothek für schema-first "
             "strukturierte Extraktion mit Feedback-Retries und CI-tauglicher Eval-Harness. Dazu "
             "kommen Klassifizierungs- und Zusammenfassungs-Pipelines mit LLMs und produktive "
             "n8n-Workflow-Vorlagen."],
            ["Was ist der tägliche Jobmarkt-Sweep?",
             "Eine Pipeline, die täglich 1.372 Arbeitgeber-Boards und {sources} Quellen scannt, "
             "die Region jeder Stelle belegt, dedupliziert und einen Snapshot veröffentlicht. Der "
             "Snapshot vom {snapshot_date} enthielt {live_postings} Live-Stellen von {companies} "
             "Unternehmen; {tracked_urls} eindeutige URLs wurden über {snapshots} Snapshots "
             "verfolgt. Die Ergebnisse speisen ein statisches Dashboard, den Newsletter und den "
             "Job-Market-MCP-Server."],
            ["Was ist NodeTrak?",
             "NodeTrak ist eine offline-first Progressive Web App für anonyme Störungsmeldungen "
             "in der Fabrikhalle, gebaut mit React 19, TypeScript, Express und SQLite. Meldungen "
             "warten in IndexedDB, synchronisieren bei Netzrückkehr und enthalten keine Spalte "
             "für Verfasser, Gerät oder Sitzung, sodass eine Meldung nicht einer Person "
             "zugeordnet werden kann. Die App erfüllt WCAG 2.2 AA und kommt mit 46 Vitest-Tests "
             "und 5 Playwright-Specs. Ein Bestands-Tab für kleine Läden hält einen Katalog mit "
             "10.000 Artikeln samt Regalplätzen und direkter Zählung. Manager können einen "
             "Rundgang für einen Abschnitt anfragen; Zählungen und Artikel unter Meldebestand "
             "erscheinen innerhalb von Sekunden im Dashboard, und JSON- sowie CSV-Exporte "
             "speisen eine Bestellliste. Eine Menge ist der letzte Blick aufs Regal, kein "
             "Live-Abgleich mit der Kasse."],
            ["Welchen Abschluss und Hintergrund hat David Buchan?",
             "Er hat einen BSc (Hons) Computing & IT der Open University, 2026 mit Upper "
             "Second-class Honours (2:1) abgeschlossen. Vor dem Wechsel in die Informatik "
             "verbrachte er mehr als 13 Jahre in Operations und Systemen, darunter fünf Jahre "
             "bei der Lloyds Banking Group sowie Stationen bei der Deutschen Post, Mindstretchers "
             "und Amazon. Er ist Quereinsteiger mit öffentlich nachweisbarer Arbeit."],
            ["Wie kann ich David Buchan kontaktieren?",
             "E-Mail an davidbuchan1000@googlemail.com oder über LinkedIn unter "
             "linkedin.com/in/david-a-buchan. Er antwortet auf ernsthafte Anfragen innerhalb "
             "von 24 Stunden."],
        ],
    },
    "contact": {
        "label": "06 / Kontakt",
        "h2": "Sie suchen jemanden für KI, Data oder Automation?",
        "p": (
            "Ich suche meine erste feste Rolle, Junior bis Mid-Level, vollständig remote in "
            "Deutschland oder Großbritannien. Erzählen Sie mir, woran Sie arbeiten, und ich "
            "antworte innerhalb von 24 Stunden."
        ),
        "cta": "E-Mail schreiben",
        "cv": "CV herunterladen",
        "links": [
            ["LinkedIn", "https://www.linkedin.com/in/david-a-buchan/"],
            ["GitHub", "https://github.com/Reaver1000"],
            ["Substack", "https://remotenotamerica.substack.com"],
            ["dev.to", "https://dev.to/reaver1000"],
        ],
    },
}
