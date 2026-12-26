---
name: website-design
description: Design system and workflow for the Nordicspan website (nordicspan.org). Use whenever you create, restyle or restructure any page, section, component or copy on the site, including adding pages, events, members or team profiles, so changes stay consistent with the premium editorial identity and get verified at desktop and mobile widths.
---

# Nordicspan website design

Nordicspan should read as an **established, international, founder-led institution**. It is not a startup accelerator, consultancy or event organizer. The look is premium, Scandinavian and editorial: calm, typographic, generous but not wasteful, with no decoration for its own sake.

Read `CLAUDE.md` first for the hard rules: branch policy, no AWS or DNS changes, no unconfirmed announcements.

## Principles

1. **Say less.** One idea per section and one sentence where one will do. Never repeat the tagline or the same claim across sections of a page.
2. **Editorial, not "landing page".** Use typography, rules and whitespace. No boxed cards, icons, gradients, shadows, stock imagery, badges or emoji.
3. **Consistent hierarchy.** Every section has the same shape: an eyebrow label, a short serif heading, then content. Do not invent new section patterns. Reuse the components below.
4. **Homepage stays short.** The homepage is a summary: hero, founding members strip, three pillars, hubs, featured event, one CTA, footer. Put detail on Ecosystem (collaboration, programs, locations), Members (members, categories), Events or About (mission, team).
5. **Facts only.** Never invent members, partners, people, quotes, numbers, dates or events. Use placeholders only if the owner asks for them, and never leave them visible on a page that is about to go public.

## Design tokens (fixed; do not change without the owner's approval)

All tokens are defined in `styles.css` `:root`:

| Token | Value | Use |
| --- | --- | --- |
| `--deep` | `#0c252b` | Hero, page headers, footer, gate background |
| `--ink` | `#102b31` | Body text, strong rules, dark buttons |
| `--muted` | `#536967` | Secondary text and descriptions |
| `--paper` | `#f5f4ed` | Page background |
| `--lime` | `#dce9a1` | Accent: CTA band, primary button, eyebrow on dark, "Hub" status |
| `--line` | `#d7ded6` | Hairline rules between items and sections |
| `--serif` | Georgia | `h1`, `h2`, `h3`, names, member names |
| `--sans` | Arial / Helvetica | Body, labels, navigation, buttons |

- **No external fonts, scripts, trackers or images from third parties.**
- **Type scale:**
  - `h1`: `clamp(44px,5vw,70px)`; the home hero only uses `clamp(54px,5.6vw,92px)`.
  - `h2`: `clamp(28px,2.6vw,38px)`.
  - `h3`: 21px (26px in `.col` and `.event`).
  - Body: 15–17px.
  - Labels: 11–13px uppercase with letter-spacing.

  Do not go bigger.
- **Spacing:**
  - Sections: `padding-block:64px` (44px on mobile).
  - Page header: 72/64px (48/40px on mobile).
  - Avoid stacking extra margins.
- **Breakpoints:** 960px (tablet) and 690px (mobile). Every new rule needs a mobile check.
- **Preserved assets (do not alter):** the wordmark and `.mark` logo, and the hero illustration (`.visual`, `.orbit`, `.span-line`, `.node`, `.dot`). The `favicon.svg` mark is provisional.

## Page skeleton

Every content page has an identical `<head>` (apart from the title, description, canonical URL and `og:*`), header and footer. Copy them from an existing page such as `about.html`. The skeleton must include:

- `<meta name="robots" content="noindex, nofollow">` and `<script src="gate.js"></script>` in `<head>`, while the pre-launch gate is active.
- `<link rel="stylesheet" href="styles.css">`.
- The header nav: Ecosystem · Members · Events · About · `Get involved` (`.nav-cta`, `href="#contact"`). Set `aria-current="page"` on the current page.
- `<main id="main">` and the `.skip` link.
- Exactly one `.cta` section with `id="contact"`, as the last section in `<main>`.

```html
<div class="page-head"><div class="wrap"><p class="eyebrow">Label</p><h1>Short statement.</h1><p class="lead">One or two sentences.</p></div></div>
```

## Components

**Section (label rail and content).** This is the default for everything:
```html
<section class="section" id="anchor"><div class="wrap rail">
  <div class="rail-head"><p class="eyebrow">Label</p><h2>Short heading.</h2></div>
  <div class="rail-body"><p>Optional intro sentence.</p> …content… </div>
</div></section>
```

**Ruled list.** Title and description pairs, such as programs or categories:
```html
<ul class="ruled"><li><h3>Title</h3><p>One-sentence description.</p></li></ul>
```
- An optional `<span class="kicker">Small label</span>` can go inside the `h3`.
- `ruled compact` is for name and status rows: `<li><div><h3>Oslo</h3><small>Norway</small></div><span class="status">Hub</span></li>`.
- Use `status planned` for anything not yet active.

**Columns.** Pillars or hubs. Use `.cols` (three columns) or `.cols two`:
```html
<div class="cols"><div class="col"><h3>Build better.</h3><p>…</p></div>…</div>
```

**Event row.** Use this on Events and for the featured event on the homepage:
```html
<article class="event">
  <p class="event-when"><time datetime="2027-02-28">28 Feb</time> – <time datetime="2027-03-02">2 Mar</time><span>2027</span></p>
  <div><h3>Event name</h3><p class="event-meta">City, Country · Format · Organized by X</p><p class="event-desc">Optional, Events page only.</p></div>
  <a class="text-link" href="…" target="_blank" rel="noopener">Details &amp; registration <span aria-hidden="true">↗</span><span class="sr-only"> (opens in a new tab)</span></a>
</article>
```
- Use the date format `28 Feb – 2 Mar` with an en dash and spaces, and the year in the `<span>`.
- List events in chronological order. Move past events to a "Past" section; never delete them silently.

**People.** About page, using a two-column `.people` grid. There are no photos or avatars unless the owner supplies consistent headshots.
```html
<article class="person"><h3>Full Name</h3><p class="role">Company&nbsp;AS</p><p>One or two factual sentences.</p></article>
```

**Members.**
- Homepage: `.members-strip` with `.member-names` spans.
- Members page: `ruled compact` with one `<h3>` per member.
- List members alphabetically and use `&nbsp;` before the legal suffix (`Germa&nbsp;AS`).

**Buttons and links.**
- `.button` is primary: lime on dark, ink inside `.cta`.
- `.text-link` is secondary.
- Use at most one primary button per section.
- Mark external links with `↗` and open them in a new tab with `rel="noopener"`.

## Copy voice

- Use English with US spelling ("organized", "program"), which is what the site uses today.
- Write in short declarative sentences. Headings end with a period ("Founded together.").
- Favor these concepts: permanent, founder-led, bidirectional, design partners, product validation, customer access, international commercialization.
- Avoid hype ("revolutionary", "world-class", "unlock"), startup and accelerator language ("cohort", "demo day", "apply now"), and consultancy language ("solutions", "services", "offerings").
- Do not describe Nordicspan as organizing events that partners organize. Credit the actual organizer.

## Workflow

1. **Branch.** Create a branch from up-to-date `origin/main`, named `agent/<topic>` or `fix/<topic>`. Never push to `main`.
2. **Edit the HTML and `styles.css` directly.** There is no build step and no generator in the repo.
   - Add new CSS next to related rules, and add mobile overrides in the existing media queries.
   - Remove CSS that is no longer used.
3. **New page:**
   - Copy the skeleton.
   - Add the page to the header nav and footer links on **every** page (only if the owner wants it in the nav).
   - Add it to `sitemap.xml`.
   - Add it to the README file table.
4. **Removed or renamed page:** leave a small meta-refresh redirect file (see `team.html`) so old links keep working.
5. **Verify.** Run the check script, then *look at* the screenshots at both widths and fix anything that wraps badly, overflows or looks unbalanced:
   ```sh
   python3 -m venv /tmp/pw && /tmp/pw/bin/pip install -q playwright && /tmp/pw/bin/playwright install --with-deps chromium   # first time only
   /tmp/pw/bin/python .claude/skills/website-design/check.py
   ```
   The script serves the repo, unlocks the gate, visits every page in `sitemap.xml` at 1280px and 390px, and reports:
   - the page height
   - horizontal overflow
   - broken internal links
   - console errors
   - whether the gate locks each page

   Screenshots go to `/tmp/nordicspan-check/`.
6. **Report and hand over.**
   - Report the results, including any failures, in the PR description.
   - Commit with a descriptive message and push the branch.
   - Give the owner the `pull/new/<branch>` link. The agent cannot open PRs.

## Pre-flight checklist

- [ ] No invented facts, and no visible placeholders.
- [ ] Only existing components are used, and the homepage hasn't grown.
- [ ] The header, footer and `<head>` are consistent across pages, and `aria-current` is correct.
- [ ] Exactly one `#contact` CTA per page.
- [ ] `gate.js` and `noindex` are on every content page. `CNAME` and `_config.yml` are untouched.
- [ ] The check script is clean, and you have looked at the screenshots at desktop and mobile widths.
