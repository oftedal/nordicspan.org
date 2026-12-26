---
name: website-design
description: Design system and workflow for the Nordicspan website (nordicspan.org). Use whenever you create, restyle or restructure any page, section, component or copy on the site, including adding pages, events, members, partners or team profiles, so changes match the approved Nordicspan look and get verified at desktop and mobile widths.
---

# Nordicspan website design

Nordicspan should read as an **established, international, founder-led ecosystem**. It is not a startup accelerator, consultancy or event organizer. The look is premium and Scandinavian. It has real visual rhythm: deep green hero and headers, a light-green band, bordered cards, ruled lists and a lime contact box.

Read `CLAUDE.md` first for the hard rules: branch policy, no AWS or DNS changes, no unconfirmed announcements.

## What the owner approved, and what they rejected

- **Approved:** the original design, with the "Two continents. One ecosystem." hero and illustration, the pillar strip, the green `.model` band, cards and the lime contact box. It has been tidied up with tighter spacing and slightly smaller headings.
- **Rejected:** a sparse, text-only "editorial" refactor. It used a label column on the left, thin rules everywhere and no cards, cut a lot of content and rewrote the copy. The owner found it too plain, too short and off in tone. **Do not move the site back in that direction.** Specifically:
  - do not remove cards, bands or color
  - do not cut sections to make pages shorter unless asked
  - do not rewrite existing copy unless asked

## Principles

1. **Keep the approved copy.** Reuse existing wording. When new copy is needed, match its voice (see Copy voice) and keep it brief.
2. **Visual rhythm.** Alternate the paper background with the green `.model` band (never two green bands in a row), and use cards for parallel items. Every page ends with the lime contact box.
3. **Consistent hierarchy.** Sections open with `.section-top`: an eyebrow, a serif `h2`, and an optional `.sub` on the right. The exceptions are the hero, the pillar strip and the program list, which uses `.program-grid`. Reuse the components below instead of inventing new ones.
4. **Don't repeat.** Each piece of content has one home page (see Site map). The homepage News section may summarize the latest events, with a link to the full page.
5. **Facts only.** Never invent members, partners, people, quotes, numbers, dates or events. No visible placeholders, with one owner-approved exception: the "TBD" card for the Aars AS representative on the About page. Replace it only when the owner names the person. There are no named partners or advisors yet.

## Site map

| Page | Content |
| --- | --- |
| `index.html` | Hero, pillar strip, News (latest announcement and upcoming event), bidirectional model (green band), programs, locations, contact. **No founders list on the homepage** (owner's decision) |
| `about.html` | Why Nordicspan (mission), founding team |
| `members.html` | Members by category (Startups, Investors, Industrial, Commercial, Collaborating organizations), membership types. **No founders list** (owner's decision): founders appear only through the founding team on About |
| `events.html` | Upcoming events (and a "Past" section once there are any) |
| `partners.html` | Partner types: design partners, research and talent, channel partners. Add named partners only once the owner confirms them |

Navigation: **About · Members · Events · Partners · [Get involved]**. The Get involved button is `.nav-cta` with `href="#contact"`. The old URLs `team.html` and `ecosystem.html` are meta-refresh redirects. Keep them.

## Design tokens (fixed; change only with the owner's approval)

These come from `styles.css` `:root`:

| Token | Value | Use |
| --- | --- | --- |
| `--deep` | `#0c252b` | Hero, page headers, footer |
| `--ink` | `#102b31` | Text, strong rules, dark button in the contact box |
| `--muted` | `#536967` | Secondary text |
| `--paper` | `#f5f4ed` | Page background |
| `--lime` | `#dce9a1` | Contact box, primary button, eyebrow on dark, "Hub" status |
| `--line` | `#d7ded6` | Hairlines and card borders |
| `#e5e9dc` | (literal) | Green band background (`.model`) with `#b6c3b4` rules |
| `--serif` | Georgia | `h1`, `h2`, `h3`, names |
| `--sans` | Arial / Helvetica | Body, labels, navigation, buttons |

- **Type scale:**
  - Hero `h1`: `clamp(58px,6.3vw,108px)`. This is the original size; don't change it.
  - Page-header `h1`: `clamp(48px,5.4vw,80px)`.
  - `h2`: `clamp(38px,4.2vw,56px)`.
  - Card `h3`: 27px.
  - Body: 15–18px.
  - Eyebrows: 11px uppercase with `.16em` letter-spacing.
- **Spacing:**
  - Sections: `padding-block:80px` (64px at ≤960px, 52px at ≤690px).
  - Page header: 84/76px.
  - Contact box: 72px.
- **Breakpoints:** 960px and 690px. Check every new rule at both.
- **Never alter:** the wordmark and `.mark` logo, or the hero illustration (`.visual`, `.orbit*`, `.gridlines`, `.span-line`, `.node`, `.dot`, `.visual-caption`).
- **No external fonts, scripts, trackers or third-party images.**

## Page skeleton

Copy the `<head>`, header and footer from an existing page (for example `partners.html`). Change only the title, description, `og:*`, canonical URL and the `aria-current="page"` link. The skeleton must keep:

- `<meta name="robots" content="noindex, nofollow">` and `<script src="gate.js"></script>`, while the pre-launch gate is active.
- `<main id="main">` and the `.skip` link.
- A sub-page header:
  ```html
  <div class="page-hero"><div class="wrap"><p class="eyebrow">Label</p><h1>Short<br>statement.</h1><p class="lead">One or two sentences.</p></div></div>
  ```
- The footer, with the wordmark, "Two continents. One ecosystem.", the nav links plus Contact, and "© Nordicspan" / "Oslo · Silicon Valley".

## Components

**Section header.** Use this at the start of every section:
```html
<section class="team-section" id="anchor"><div class="wrap">
  <div class="section-top"><div><p class="eyebrow">Label</p><h2>Heading.</h2></div><p class="sub">One supporting sentence.</p></div>
  …content…
</div></section>
```
- On sub-pages, consecutive `.team-section`s get a hairline between them automatically.
- For a light-green band, use `class="model"`.

**Cards.** Use these for three parallel items: membership types, partner types, and so on.
```html
<div class="cards"><article class="card"><h3>Title</h3><p>One or two sentences.</p></article>…</div>
```
Use three cards per row (two at ≤960px, one at ≤690px). Prefer three or six cards. Don't leave a lonely card on its own row.

**Pillar strip.** Homepage only, directly under the hero: `.strip > .wrap > .pillar` with `<strong>` and `<span>`.

**Routes (two directions).** Inside a `.model` band: `.routes > article.route` with `.direction`, `h3` and `p`.

**Program list.** Two columns: the intro on the left, `.program-list > article.program` (`h3` and `p`) on the right, inside `.program-grid`.

**Locations.** Inside `#locations`, use `.regions` → `.region` (`h3` continent) → `ul.city-list` → `li.city`:
```html
<li class="city planned"><span><strong>Stockholm</strong><small>Sweden</small></span><span class="status planned">Planned</span></li>
```
Use `class="status"` with the text "Hub" for active hubs.

**Member categories.** The Members section on `members.html` uses one row per category. Keep the category order. Link member names to their website when the owner provides it. A category with no confirmed members shows `<li class="tba">To be announced</li>`:
```html
<ul class="member-groups"><li class="member-group"><h3>Startups</h3><ul class="group-members"><li><a href="https://guidan.io/" target="_blank" rel="noopener">Guidan Inc<span class="ext" aria-hidden="true">↗</span><span class="sr-only"> (opens in a new tab)</span></a></li>…</ul></li>…</ul>
```

**People.** About page. Use the `.people` grid (three across on desktop) and `.person` cards with initials:
```html
<article class="person"><div class="avatar" aria-hidden="true">AS</div><h3>Full Name</h3><p class="role">Company&nbsp;AS</p><p class="location">Oslo · Silicon Valley</p><p class="bio">One or two factual sentences.</p></article>
```

**Event.** Events page, and the homepage News section (`section.news#news`, eyebrow "News", directly under the pillar strip):
```html
<ul class="event-list"><li class="event">
  <div class="event-date"><time datetime="2027-02-28">28 Feb</time> – <time datetime="2027-03-02">2 Mar</time><span>2027</span></div>
  <div class="event-body"><p class="event-meta">City, Country · Format</p><h3>Event name</h3><p>Description. Organized by X.</p>
  <a class="button" href="…" target="_blank" rel="noopener">Event details &amp; registration <span aria-hidden="true">↗</span><span class="sr-only"> (opens in a new tab)</span></a></div>
</li></ul>
```
- Use the date format `28 Feb – 2 Mar` with an en dash and spaces, and the year in the `<span>`.
- List events chronologically. Credit the real organizer.
- Move past events to a "Past" section; never delete them silently.

**Contact box.** Exactly one per page, last in `<main>`:
```html
<section class="contact" id="contact"><div class="wrap"><div><p class="eyebrow">Get involved</p><h2>Let's build across borders.</h2></div>
<div><p>One sentence inviting the reader in.</p><a class="button" href="mailto:hello@nordicspan.org?subject=Nordicspan%20-%20Topic">Contact Nordicspan <span aria-hidden="true">↗</span></a></div></div></section>
```

**Buttons and links.**
- `.button` is the primary style.
- `.text-link` is secondary. Use it in a `<p class="more">` for "All events →" style links.
- Mark external links with `↗` and open them in a new tab with `rel="noopener"`.

## Copy voice

- Use English with US spelling ("organized", "program").
- Write warm, confident, declarative sentences. Headings end with a period ("Founded together.", "Not a one-way bridge.").
- Use the existing vocabulary: permanent, founder-led, two-way or bidirectional, design partners, validation, customers, scale internationally, across borders.
- Avoid hype ("revolutionary", "world-class", "unlock"), accelerator language ("cohort", "demo day", "apply now") and consultancy language ("solutions", "services").

## Workflow

1. **Branch.** Create a branch from an up-to-date `origin/main`, named `agent/<topic>` or `fix/<topic>`. Never push to `main`.
2. **Edit directly.** Edit the HTML and `styles.css` directly; there is no build step.
   - Put new CSS next to related rules, and mobile overrides in the existing media queries.
   - Remove CSS that is no longer used.
   - Watch out for GitHub merge-conflict resolutions that drop CSS. Event styles were lost that way once. After merging, check that the components still have their styles.
3. **New or renamed pages:**
   - For a new page, update the nav and footer on **every** page (if it belongs in the nav), plus `sitemap.xml` and the README file table.
   - When renaming or removing a page, leave a meta-refresh redirect (see `team.html`).
4. **Verify.** Run the check script, then **look at the screenshots** at both widths. Fix anything that wraps badly, overflows or looks unbalanced.
   ```sh
   python3 -m venv /tmp/pw && /tmp/pw/bin/pip install -q playwright && /tmp/pw/bin/playwright install --with-deps chromium   # first time only
   /tmp/pw/bin/python .claude/skills/website-design/check.py
   ```
   The script serves the repo, unlocks the gate and visits every page in `sitemap.xml` at 1280px and 390px. It reports the gate status, page height, horizontal overflow, broken internal links, console errors and the single `#contact` box. Screenshots go to `/tmp/nordicspan-check/`.
5. **Report and hand over.** Commit and push the branch. Report the results, including any failures, and give the owner the `pull/new/<branch>` link. The agent cannot open PRs.

## Pre-flight checklist

- [ ] No invented facts, and no visible placeholders.
- [ ] Approved copy is kept, and the look matches the original style: cards, bands and the lime box are intact.
- [ ] Only existing components are used. Sections start with `.section-top`, apart from the documented exceptions.
- [ ] Header, footer and `<head>` are consistent, `aria-current` is correct, and there's exactly one `#contact` per page.
- [ ] `gate.js` and `noindex` are on every content page. `CNAME` and `_config.yml` are untouched.
- [ ] The check script is clean, and you have looked at the desktop and mobile screenshots.
