"""Render the one-page CV PDF into assets/david-buchan-cv.pdf.

Usage: python generate_cv.py
Requires Playwright (Python) with Chromium installed.
"""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
FONTS = ROOT / "assets" / "fonts"
OUT = ROOT / "assets" / "david-buchan-cv.pdf"


def b64(name):
    return base64.b64encode((FONTS / name).read_bytes()).decode("ascii")


HTML = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<style>
@font-face {{ font-family: "SG"; src: url(data:font/woff2;base64,{b64('SpaceGrotesk.woff2')}) format("woff2"); font-weight: 300 700; }}
@font-face {{ font-family: "IS"; src: url(data:font/woff2;base64,{b64('InstrumentSerif-Regular.woff2')}) format("woff2"); }}
@page {{ size: A4; margin: 13mm 14mm 12mm 14mm; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; color: #111a27; font: 9.4pt/1.45 "SG", sans-serif; }}
a {{ color: #111a27; text-decoration: none; }}
.head {{ display: flex; justify-content: space-between; align-items: flex-end; gap: 20px; border-bottom: 2px solid #08111f; padding-bottom: 10px; margin-bottom: 12px; }}
h1 {{ margin: 0; font: 400 32pt/1 "IS", Georgia, serif; letter-spacing: -0.5px; }}
.role {{ margin: 3px 0 0; font: 600 10.5pt "SG", sans-serif; color: #b8430b; }}
.contact {{ text-align: right; font-size: 8.3pt; line-height: 1.55; color: #4d5868; }}
.contact b {{ color: #111a27; font-weight: 600; }}
.grid {{ display: grid; grid-template-columns: 1.55fr 1fr; gap: 22px; }}
h2 {{ margin: 13px 0 6px; font: 700 8pt "SG", sans-serif; letter-spacing: 1.4px; text-transform: uppercase; color: #b8430b; }}
h2:first-child {{ margin-top: 0; }}
p {{ margin: 0 0 5px; }}
.profile {{ font-size: 9.4pt; line-height: 1.5; }}
.job {{ margin-bottom: 9px; break-inside: avoid; }}
.job-head {{ display: flex; justify-content: space-between; align-items: baseline; gap: 10px; }}
.job h3 {{ margin: 0; font: 600 9.8pt "SG", sans-serif; }}
.date {{ white-space: nowrap; font: 500 8pt ui-monospace, Consolas, monospace; color: #4d5868; }}
.job-title {{ margin: 1px 0 3px; font-style: italic; color: #4d5868; font-size: 8.9pt; }}
ul {{ margin: 0 0 0 13px; padding: 0; }}
li {{ margin: 0 0 2.5px; padding-left: 2px; }}
li::marker {{ color: #b8430b; }}
.project {{ margin-bottom: 8.5px; break-inside: avoid; }}
.project h3 {{ margin: 0; font: 600 9.6pt "SG", sans-serif; }}
.stack {{ margin: 1px 0 3px; font: 500 7.9pt ui-monospace, Consolas, monospace; color: #4d5868; }}
.skill {{ margin-bottom: 4.5px; font-size: 8.9pt; line-height: 1.45; }}
.skill b {{ font-weight: 600; color: #111a27; }}
.edu {{ margin-bottom: 7px; font-size: 9pt; }}
.edu b {{ font-weight: 600; }}
.note {{ margin-top: 9px; padding-top: 7px; border-top: 1px solid #d4cdbd; font-size: 8pt; color: #4d5868; }}
@media print {{ .job, .project {{ break-inside: avoid; }} }}
</style></head><body>
<div class="head">
  <div>
    <h1>David Buchan</h1>
    <p class="role">AI Engineer · LLM systems, MCP tooling and data automation</p>
  </div>
  <div class="contact">
    Erfurt, Germany · UK citizen<br>
    +49 170 773 29 11 · <b>davidbuchan1000@googlemail.com</b><br>
    reaver1000.github.io · github.com/Reaver1000<br>
    linkedin.com/in/david-a-buchan
  </div>
</div>
<div class="grid">
  <div>
    <h2>Profile</h2>
    <p class="profile">AI engineer with a shipped portfolio across LLM tooling, MCP servers, data pipelines and full-stack web applications. I build end-to-end systems, test them, and publish the data behind them. BSc (Hons) Computing &amp; IT, Open University, 2026 (Upper Second-class Honours, 2:1). 13+ years of operations and systems experience. Based in Erfurt, Germany; open to fully remote roles in Germany and the UK. English native, German C1 spoken.</p>

    <h2>Selected engineering work</h2>
    <div class="project">
      <h3>NodeTrak · Offline-first PWA for anonymous fault reporting</h3>
      <div class="stack">React 19 · TypeScript · Express · SQLite · IndexedDB · Google OAuth · Vitest · Playwright</div>
      <ul>
        <li>Designed and built schema-level anonymity: the logs table has no author, device or session column, so a report cannot be attributed to its reporter.</li>
        <li>Captured reports in IndexedDB and synced them with at-least-once delivery, clearing the local queue only after server confirmation.</li>
        <li>Built manager dashboard with Pareto ranking, downtime pairing from failure and resolution events, QR machine labels, workplace setup templates for ten environments and a stock tab for small shops with a CSV-loadable product catalogue, inline shelf counts, manager walk-rounds, live dashboard updates and CSV/JSON export for order systems.</li>
        <li>46 Vitest tests (25 unit, 21 integration) plus 5 Playwright specs; WCAG 2.2 AA and 100 Lighthouse accessibility; Docker and Fly.io config; MIT licence.</li>
      </ul>
    </div>
    <div class="project">
      <h3>The Daily Sweep · Daily job-market data pipeline</h3>
      <div class="stack">Python · SQL · pandas · SQLite · Playwright · Substack</div>
      <ul>
        <li>Built a daily pipeline that scans 1,372 employer boards across 12 sources, proves each posting's region, deduplicates and publishes 62,000+ live postings from 1,700+ companies.</li>
        <li>Added provider-level region checks (Workday JSON-LD, Greenhouse office, Ashby and Adzuna fields) that drop unprovable rows; failed crawls are not published.</li>
        <li>Ships a static dashboard, daily free and paid newsletter, MCP server and a verified role feed with live HTTP checks.</li>
      </ul>
    </div>
    <div class="project">
      <h3>Job Market MCP · Claude skill and MCP server</h3>
      <div class="stack">Python · Model Context Protocol · SQL · daily snapshot</div>
      <ul>
        <li>Exposed eight read-only tools over the daily dataset for live counts, remote share, ghost jobs, company histories, junior experience bars and pay transparency.</li>
      </ul>
    </div>
    <div class="project">
      <h3>Other public work</h3>
      <div class="stack">LLM APIs · DuckDB WASM · PyTorch · ONNX · CI</div>
      <ul>
        <li><b>LLM Contract:</b> schema-first structured extraction with feedback retries and a CI-safe eval harness. <b>SQL Query Playground:</b> 55 tested SQL templates, 115 tests, in-browser DuckDB WASM demo.</li>
        <li><b>Remote Job Engine:</b> 14-step job discovery pipeline over nine sources with LLM scoring. <b>Trade State Classifier:</b> fine-tuned YOLO26n-cls vision model.</li>
      </ul>
    </div>

    <h2>Experience</h2>
    <div class="job">
      <div class="job-head"><h3>Amazon DSP, Erfurt, Germany</h3><span class="date">Sep 2025 to present</span></div>
      <p class="job-title">Associate, automated print production</p>
      <ul>
        <li>Operate and monitor a multi-million automated printing line in a high-throughput production environment.</li>
        <li>Diagnose equipment and workflow issues under time pressure; support handoffs between printing, secondary manufacturing and downstream logistics.</li>
      </ul>
    </div>
    <div class="job">
      <div class="job-head"><h3>Deutsche Post, Erfurt, Germany</h3><span class="date">Sep 2017 to Sep 2025</span></div>
      <p class="job-title">Postman</p>
      <ul>
        <li>Worked independently to fixed schedules and service requirements; resolved daily exceptions and route problems without supervision.</li>
        <li>Relocated to Germany and completed a computing degree alongside full-time work.</li>
      </ul>
    </div>
    <div class="job">
      <div class="job-head"><h3>Lloyds Banking Group, Glasgow, UK</h3><span class="date">Mar 2011 to Jun 2016</span></div>
      <p class="job-title">Data Analyst, Call Sourcing (Sep 2015 to Jun 2016); Customer Service Advisor; Core Banking Operative</p>
      <ul>
        <li>Analysed call trends and customer interactions to identify operational patterns and quality issues; produced structured feedback and coaching recommendations for managers.</li>
        <li>Applied quality, data-handling and compliance standards under risk and fraud controls in a regulated financial-services environment.</li>
      </ul>
    </div>
    <div class="job">
      <div class="job-head"><h3>Mindstretchers Ltd, Auchterarder, UK</h3><span class="date">Feb 2009 to Feb 2011</span></div>
      <p class="job-title">System Administrator, early startup employee</p>
      <ul>
        <li>Joined a three-person startup that grew to multi-million GBP turnover; maintained servers, supported IT purchasing and trained new team members.</li>
      </ul>
    </div>
  </div>

  <div>
    <h2>Technical skills</h2>
    <div class="skill"><b>Languages:</b> Python, SQL, TypeScript, JavaScript, Bash, HTML/CSS</div>
    <div class="skill"><b>AI and LLMs:</b> OpenAI, Anthropic and Gemini APIs; MCP servers; Claude skills; structured extraction; eval harnesses; prompt pipelines; n8n</div>
    <div class="skill"><b>Data:</b> pandas, DuckDB, PostgreSQL, SQLite, ETL design, schema mapping, deduplication, validation, reporting</div>
    <div class="skill"><b>Web:</b> React 19, Node.js, Express, Vite, REST APIs, IndexedDB, PWAs, OAuth 2.0, JWT verification</div>
    <div class="skill"><b>Testing and delivery:</b> Vitest, pytest, Supertest, Playwright, GitHub Actions CI, Docker, Fly.io, Linux</div>
    <div class="skill"><b>Machine learning:</b> PyTorch, ONNX, YOLO, Whisper, VLM-assisted labelling</div>

    <h2>Education</h2>
    <div class="edu">
      <b>The Open University</b> · BSc (Hons) Computing &amp; IT<br>
      Oct 2022 to Sep 2026 · Upper Second-class Honours (2:1)<br>
      Software engineering, data science, cybersecurity, machine learning and AI, networking, systems thinking, web technologies.
    </div>
    <div class="edu">
      CCNA Module 1: Networking Basics, Perth College<br>
      Introduction to Web Page Design, Perth College
    </div>

    <h2>Languages</h2>
    <div class="edu">English: native<br>German: professional working proficiency (C1 spoken)</div>

    <h2>Writing and profiles</h2>
    <div class="edu">
      dev.to/reaver1000 · technical articles on AI, data pipelines and testing<br>
      github.com/Reaver1000 · code and public demos<br>
      remotenotamerica.substack.com · daily job-market newsletter
    </div>
    <p class="note">Last updated December 2026. Source and case studies: reaver1000.github.io</p>
  </div>
</div>
</body></html>"""


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.set_content(HTML, wait_until="load")
        page.pdf(path=str(OUT), format="A4", print_background=True,
                 margin={"top": "13mm", "right": "14mm", "bottom": "12mm", "left": "14mm"})
        browser.close()
    print("wrote", OUT, OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
