# Nordicspan.org

**Two continents. One ecosystem.**

Public website for Nordicspan, an emerging founder-led, bidirectional Nordic–Silicon Valley technology ecosystem.

## Development

Plain HTML and CSS. No package manager, build command, external font, or third-party runtime is required.

```sh
git clone https://github.com/oftedal/nordicspan.org.git
cd nordicspan.org
python3 -m http.server 8000
```

Open http://localhost:8000. For Claude Code, run `claude` from the repository directory in another terminal.

- `index.html`: landing page and responsive styles
- `favicon.svg`: provisional Nordicspan brand mark
- `404.html`: fallback page
- `robots.txt`, `sitemap.xml`: search engine discovery
- `.nojekyll`: deploy the files without Jekyll processing

## Deploy

GitHub Pages is configured to deploy from the root of `main`. Commit and push changes and monitor the Pages build in GitHub Actions. Until the custom domain is active, the expected Pages URL is https://oftedal.github.io/nordicspan.org/.

## Custom domain

1. Verify nordicspan.org in the owner's GitHub Pages account settings, using the TXT record generated there. Retain that record.
2. Set the GitHub Pages repository custom domain to `nordicspan.org` (GitHub adds a CNAME file).
3. Configure apex A records for GitHub Pages and a `www` CNAME pointing to `oftedal.github.io`. Keep DNS-only while provisioning the certificate; do not change mail records.
4. Wait for DNS to resolve and enable Enforce HTTPS in Pages settings.
5. Configure nordicspan.net and nordicspan.no (including www variants) to permanently redirect to the canonical domain; preserve paths and query strings.

See [GitHub Pages custom-domain documentation](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site).

## Content and launch notes

- The site uses English, with a provisional brand identity.
- Programs are described as being developed. Do not announce members, dates, partnerships or funding details until approved for public release.
- Confirm that hello@nordicspan.org exists and receives mail before launch, or replace the mailto address in index.html.
- The site has no tracking, external scripts, or contact form backend.
