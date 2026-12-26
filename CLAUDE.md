# CLAUDE.md

Guidance for Claude Code in this repository. Read `README.md` for hosting, domains and content guidelines.

For any design, layout, page or copy change, follow the `website-design` skill (`.claude/skills/website-design/SKILL.md`) and run its `check.py` before handing over.

## Hard rules

- Never push to `main` or `master`. Work on `agent/<topic>` or `fix/<topic>` branches and open a pull request.
- No force pushes, no branch or tag deletion, no tags.
- Do not modify AWS (CloudFront, Route 53, ACM) or DNS unless the owner explicitly asks.
- Do not publish unconfirmed founding members, partners, events, dates or funding. Confirmed founding members (listed on `index.html` and `members.html`): 4E Capital AS, Aars AS, AMESTO Group AS, CLG Partners, Germa AS. Confirmed events are listed on `events.html`.
- Treat `hello@nordicspan.org` as unconfirmed until the owner says otherwise.

## Architecture

- Static HTML and CSS. No framework, build step, backend, external fonts, scripts or tracking.
- Shared styles are in `styles.css`. `404.html` stays self-contained with inline styles, kept visually consistent. Every content page loads `gate.js` synchronously in `<head>` while the pre-launch gate is active.
- All pages share one editorial layout: dark page header, then `section.section > .rail` (label column + content), `.ruled` lists, a single lime `.cta` (`id="contact"`, the target of the header's Get involved link) and a minimal footer. Reuse these components instead of adding cards or new patterns.
- Header navigation: Ecosystem, Members, Events, About, Get involved. Keep the header, footer and `<head>` identical across pages apart from the title, description, canonical URL and `aria-current`.
- Keep the homepage short: detail belongs on Ecosystem (programs, locations, collaboration), Members (members, categories) or About (mission, team).
- The founding team is on `about.html`. There are no advisors yet. Do not add placeholder profiles.
- Keep it this simple unless there is a compelling reason to change, and raise that with the owner first.
- Keep the `CNAME` file (`nordicspan.org`) and `_config.yml` in place. Pages builds with Jekyll. Do not add front matter to site files, and add any new repository-only files to `exclude` in `_config.yml`.

## Before opening a PR

- Preview with `python3 -m http.server 8000` and check desktop and mobile widths (the breakpoints are 960px and 690px).
- Keep canonical and Open Graph URLs, `sitemap.xml` and `robots.txt` pointing to `https://nordicspan.org/`.
- If you add a page, add it to `sitemap.xml`.
- Preserve accessibility: the skip link, focus styles, `prefers-reduced-motion` and meaningful alt or aria text.

## Voice

Premium, Scandinavian, international and institutional. Write in English. Nordicspan is a permanent, founder-led, bidirectional ecosystem, not an event organizer, consultancy or accelerator.
