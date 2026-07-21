# WI Evidence-Led Homepage Implementation Plan

> **For Hermes:** Execute this plan directly against the canonical repository. Do not deploy or push without a separate explicit instruction.

**Goal:** Replace the inherited Open Design static export with a focused, accessible Workflow Intelligence homepage that explains the real personalised-agent service through credible operational artefacts.

**Architecture:** Use a deliberately small static site: one self-contained `index.html`, one same-origin stylesheet, a minimal verification script, and only WI-specific metadata/crawl files. The page is progressively enhanced only for navigation; all content and proof surfaces remain visible without JavaScript.

**Tech stack:** Semantic HTML, CSS, a minimal inline JavaScript mobile-navigation toggle, Python stdlib validation, browser verification.

---

### Task 1: Establish a clean WI-only static surface

**Objective:** Remove template routes, built assets, remote dependencies, and inherited brand material so the public directory contains only files needed for WI.

**Files:**
- Delete: inherited locale, blog, craft, plugin, system, template, skill, Astro, and public-export directories/files.
- Keep: `docs/` and `.git/`.
- Create: `assets/wi-homepage.css`, `scripts/verify_homepage.py`, `robots.txt`, `sitemap.xml`.
- Replace: `_headers`, `_redirects`, `llms.txt`, `index.html`.

**Steps:**
1. List tracked root files and preserve only documentation plus the new WI web surface.
2. Delete inherited static-export content through git-aware removal.
3. Do not retain old images, Open Design logos, scripts, navigation, analytics, GitHub calls, redirects, or multilingual routes.
4. Add restrictive, static-host-appropriate headers and an empty/no-op redirect file.

**Verification:**
```bash
git ls-files | grep -E '(^_astro/|^ar/|^blog/|^plugins/|^skills/|open-design)' && exit 1 || true
```

### Task 2: Build the static evidence-led homepage

**Objective:** Replace `index.html` with the approved WI structure and canonical offer language.

**Files:**
- Replace: `index.html`
- Create: `assets/wi-homepage.css`

**Steps:**
1. Add honest metadata, canonical URL, and no third-party analytics or remote assets.
2. Build semantic sections: header, hero with Agent setup brief, promise band, how WI works, agent examples, governance/control, CTA, footer.
3. Use only explanatory service artefacts: role/context/connection/model/permission/escalation; connection map; operations loop; governance record.
4. Preserve WI’s positioning: design, deploy, operate, monitor, maintain, adapt, govern, and audit secure personalised agents inside existing company software/channels/model preferences.
5. Use warm neutral surfaces, ink type, a restrained oxide accent, crisp rules, and responsive no-JavaScript content. Use text for the WI wordmark rather than treating an unapproved mark as a logo.
6. Use an honest contact action (`mailto:hello@workflow-intelligence.io`) rather than inherited GitHub/placeholder actions.

**Verification:**
```bash
python3 scripts/verify_homepage.py
```

### Task 3: Add mechanical acceptance checks

**Objective:** Prevent regression to template/foreign content and establish a repeatable launch gate.

**Files:**
- Create: `scripts/verify_homepage.py`

**Steps:**
1. Parse root `index.html` with the Python stdlib.
2. Fail if prohibited scaffold terms/URLs appear: Open Design, Paperclip, nexu-io, GitHub API, static.workflow-intelligence.io, or remote image URLs.
3. Fail if required service language and all planned structural section IDs are absent.
4. Fail if the site references old Astro asset paths.
5. Emit a concise pass report that includes HTML byte size and checked constraints.

**Verification:**
```bash
python3 scripts/verify_homepage.py
```

### Task 4: Verify the real rendered page locally

**Objective:** Verify desktop, mobile, no-JavaScript resilience, accessibility semantics, and absence of console errors before any deployment discussion.

**Files:**
- No planned code changes unless verification finds a defect.

**Steps:**
1. Serve the repo with a local static HTTP server.
2. Open the homepage in the browser and inspect the first viewport plus every major section.
3. Verify mobile navigation, focus visibility, and semantic structure.
4. Inspect browser console for errors.
5. Run the Python verification script and a git diff review.

**Verification:**
```bash
python3 scripts/verify_homepage.py
# Browser: local root page, desktop and mobile rendering, console clean.
git diff --check
git status --short
```

### Task 5: Prepare a reviewable change set

**Objective:** Commit only verified canonical-site changes locally; do not push or synchronize production.

**Files:**
- Commit only WI homepage source, integrity script, metadata/crawl files, and this plan.

**Steps:**
1. Confirm no generated brand-deck artifacts are included in the commit.
2. Commit the implementation after fresh verification.
3. Report the local commit and review evidence. Seek explicit approval before GitHub push or production deployment.
