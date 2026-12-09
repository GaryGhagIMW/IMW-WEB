# imw.ca on GitHub Pages

The public site in `www/` is a static 1:1 mirror of https://imw.ca (pages, theme CSS/JS, images, and fonts). GitHub Pages serves files only. It does not run WordPress or PHP.

## What is identical

- Every public page in the Yoast sitemap (home, history, present, future, solutions, case studies, contact, and portfolio items)
- Theme, Elementor, and media files those pages load
- Internal links rewritten to root-relative paths so they stay on this host after DNS moves

## What cannot run on GitHub

- WordPress admin and Elementor editor
- Contact Form 7 submissions (`admin-ajax.php`)
- Search, carts, and any other PHP endpoint

The contact form will display, but sending it needs a later form endpoint (for example Formspree or a small worker). Do that before calling the cutover finished if inquiries must keep arriving.

## Publish

GitHub Actions workflow `.github/workflows/pages.yml` deploys the `www/` folder.

1. In the repo: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
2. Push the `main` branch. The workflow publishes the site.
3. After the first deploy, set the custom domain to `imw.ca` (the `www/CNAME` file already requests this).
4. Enable **Enforce HTTPS** once the certificate is issued.

The site also stays available on the project URL before DNS cutover:

`https://garyghagimw.github.io/IMW-WEB-Private-REPO-Sync/`

Root-relative asset paths (`/wp-content/...`) only resolve correctly on a custom domain that serves this site at the domain root. Use the local server or the custom domain to review the copy. The `github.io` project URL prefixes the repo name and will break those paths.

## DNS cutover

At the registrar or DNS host for `imw.ca`, replace the current website records with GitHub Pages.

### Apex domain `imw.ca`

| Type | Name | Value |
|------|------|-------|
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |

### `www.imw.ca`

| Type | Name | Value |
|------|------|-------|
| CNAME | `www` | `garyghagimw.github.io` |

Remove the old A/CNAME records that point `imw.ca` at the current WordPress host, or visitors will keep reaching the old server.

Lower TTL to 300 seconds a day before the change. After GitHub shows the domain as verified and HTTPS is on, raise TTL again.

Do not change MX records. Email for `@imw.ca` must keep pointing at the current mail host.

## Local review

```powershell
cd server
npm install
npm start
```

Open http://localhost:3080 and http://IMW666:3080
