# Nordicspan.org

**Two continents. One ecosystem.**

Public website for Nordicspan, a permanent, founder-led, bidirectional ecosystem connecting the Nordics and Silicon Valley.

Live at https://nordicspan.org.

## Development

Plain HTML and CSS. No framework, package manager, build step, external font, or third-party runtime.

```sh
git clone https://github.com/oftedal/nordicspan.org.git
cd nordicspan.org
python3 -m http.server 8000
```

Open http://localhost:8000. For Claude Code, run `claude` from the repository directory (see `CLAUDE.md`).

| File | Purpose |
| --- | --- |
| `index.html` | Homepage: hero, pillars, founding members, bidirectional model, programs, locations, upcoming event, contact |
| `about.html` | Why Nordicspan and the founding team |
| `members.html` | Founding members and membership categories |
| `events.html` | Upcoming events |
| `partners.html` | Partner types (no named partners until confirmed) |
| `team.html`, `ecosystem.html` | Redirects from old URLs to `about.html` and the homepage |
| `styles.css` | Shared responsive styles for all pages except `404.html` |
| `gate.js` | Pre-launch password gate (client-side only, not real security) |
| `favicon.svg` | Provisional Nordicspan brand mark |
| `404.html` | Fallback page |
| `robots.txt`, `sitemap.xml` | Search engine discovery |
| `CNAME` | GitHub Pages custom domain (`nordicspan.org`) |
| `_config.yml` | Keeps repository docs (`README.md`, `CLAUDE.md`) off the public site |

## Workflow

`main` is production and is protected.

1. Create a branch: `agent/<topic>` (agents) or `fix/<topic>`.
2. Commit and push the branch.
3. Open a pull request against `main` and review the changes locally.
4. Merging to `main` redeploys the site automatically.

## Hosting and domains

- **nordicspan.org:** the canonical site. It is served by GitHub Pages from the root of `main`, with HTTPS enforced and the domain verified in GitHub.
- **nordicspan.no and nordicspan.net (plus `www`):** these permanently redirect (HTTP 301) to `https://nordicspan.org`, preserving the path and query string.

All DNS is managed in Amazon Route 53. The secondary domains share one CloudFront distribution:

- Distribution: `E2IG4PD374R2ZR` (`d2uwqd7i73z747.cloudfront.net`)
- Redirect logic: CloudFront Function `nordicspan-canonical-redirect`
- TLS: AWS Certificate Manager (`us-east-1`), minimum policy `TLSv1.2_2025`
- DNS: Route 53 A and AAAA alias records pointing to the distribution

Do not change AWS or DNS configuration as part of website work.

See the [GitHub Pages custom-domain documentation](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site).

## Content guidelines

- English is the primary language. The tone should be premium, Scandinavian and institutional.
- Present Nordicspan as a permanent ecosystem, not an event organizer, consultancy or traditional accelerator.
- Emphasize founder-led collaboration, design partners, product validation, customer access and international commercialization.
- Describe programs as being developed. Do not announce members, partnerships, events, dates or funding until they are approved for public release.
- The visual identity is provisional.
- Confirm that `hello@nordicspan.org` exists and receives mail before relying on it, or replace the mailto address in `index.html`.
- No tracking, external scripts or contact-form backend.
