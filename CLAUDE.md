# CLAUDE.md

Guidance for Claude Code in this repository. Read `README.md` for hosting, domains and content guidelines.

For any design, layout, page or copy change, follow the `website-design` skill (`.claude/skills/website-design/SKILL.md`) and run its `check.py` before handing over.

## Hard rules

- Never push to `main` or `master`. Work on `agent/<topic>` or `fix/<topic>` branches and open a pull request.
- No force pushes, no branch or tag deletion, no tags.
- Do not modify AWS (CloudFront, Route 53, ACM) or DNS unless the owner explicitly asks.
- Do not publish unconfirmed founding members, partners, events, dates or funding. Confirmed founders: 4E Capital AS, Aars AS, AMESTO Group AS, CLG Partners, Germa AS. They appear only through the founding team on `about.html`. The owner removed the separate founders list from the homepage and the Members page, so do not add it back. Members are grouped by category on `members.html`: Startups (Guidan Inc, NorForge Inc), Investors, Industrial, Commercial and Collaborating organizations. Empty categories show "To be announced". Open Innovation Lab is a prospective collaborating organization but is NOT confirmed. Do not name it until the owner confirms. Confirmed events are listed on `events.html`. There are no confirmed partners yet, so `partners.html` describes partner types only.
- Treat `hello@nordicspan.org` as unconfirmed until the owner says otherwise.

## Architecture

- Static HTML and CSS. No framework, build step, backend, external fonts, scripts or tracking.
- Shared styles are in `styles.css`. `404.html` stays self-contained with inline styles, kept visually consistent. Every content page loads `gate.js` synchronously in `<head>` while the pre-launch gate is active.
- The visual style is the original Nordicspan design: dark hero and page headers, the pillar strip, light-green (`.model`) bands, bordered cards, ruled lists and a lime contact box. The owner rejected a sparse, text-only "editorial" refactor, so do not strip pages back to plain rules and text. The `website-design` skill documents the components.
- Header navigation: About, Members, Events, Partners, plus the `Get involved` button (`href="#contact"`). Keep the header, footer and `<head>` identical across pages apart from the title, description, canonical URL and `aria-current`.
- Every page ends `<main>` with exactly one lime `section.contact#contact`.
- Founding team: `about.html`. There is no separate founders list on any page (owner's decision). There are no named partners or advisors yet. Do not add placeholder profiles or partner names. The owner asked for the "TBD" Aars AS card (Oslo) on `about.html`, so keep it until they name the representative.
- Keep it this simple unless there is a compelling reason to change, and raise that with the owner first.
- Keep the `CNAME` file (`nordicspan.org`) and `_config.yml` in place. Pages builds with Jekyll. Do not add front matter to site files, and add any new repository-only files to `exclude` in `_config.yml`.

## Before opening a PR

- Preview with `python3 -m http.server 8000` and check desktop and mobile widths (the breakpoints are 960px and 690px).
- Keep canonical and Open Graph URLs, `sitemap.xml` and `robots.txt` pointing to `https://nordicspan.org/`.
- If you add a page, add it to `sitemap.xml`.
- Preserve accessibility: the skip link, focus styles, `prefers-reduced-motion` and meaningful alt or aria text.

## Voice

Premium, Scandinavian, international and institutional. Write in English. Nordicspan is a permanent, founder-led, bidirectional ecosystem, not an event organizer, consultancy or accelerator.
