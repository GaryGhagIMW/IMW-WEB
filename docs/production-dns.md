# Deploying imw.ca on GitHub Pages

## Deploy

- The site lives in `www/`.
- Every push to `main` runs `.github/workflows/pages.yml` (GitHub Actions), which publishes `www/` to GitHub Pages.
- In the repository settings, under Pages, set **Source** to **GitHub Actions** and **Custom domain** to `imw.ca`. Once GitHub has issued the certificate, turn on **Enforce HTTPS**.
- With the custom domain set, `www.imw.ca` redirects to `imw.ca`.

## DNS records

Apex domain `imw.ca`:

| Type | Name | Value |
|------|------|-------|
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| AAAA | `@` | `2606:50c0:8000::153` |
| AAAA | `@` | `2606:50c0:8001::153` |
| AAAA | `@` | `2606:50c0:8002::153` |
| AAAA | `@` | `2606:50c0:8003::153` |

Subdomain `www`:

| Type | Name | Value |
|------|------|-------|
| CNAME | `www` | `garyghagimw.github.io` |

Keep these records DNS-only (not proxied) until GitHub has issued its certificate for the domain.
Do not change the MX, SPF, DMARC or other email records.

Source: GitHub Docs, "Managing a custom domain for your GitHub Pages site".
