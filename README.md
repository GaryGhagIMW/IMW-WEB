# IMW Web

Exact static copy of [imw.ca](https://imw.ca), ready to become the production site on GitHub Pages when DNS is pointed here.

**GitHub:** [GaryGhagIMW/IMW-WEB-Private-REPO-Sync](https://github.com/GaryGhagIMW/IMW-WEB-Private-REPO-Sync)

| Path | What it is |
|------|------------|
| `www/` | 1:1 static mirror of the live WordPress site. This is what local and GitHub Pages serve. |
| `dev-site/` | Earlier redesign sandbox. Not the production site. |
| `docs/production-dns.md` | DNS records and GitHub Pages cutover steps. |

The WordPress export XML is a content backup. It cannot render the site by itself. `www/` is the rendered copy: pages, Elementor theme files, CSS, JavaScript, images, and fonts.

## Repository Structure

```
IMW Web/
├── dev-site/          # Modern revamped website (HTML/CSS/JS)
│   ├── index.html     # Home page
│   ├── history.html   # Company history & timeline
│   ├── present.html   # Current capabilities
│   ├── future.html    # Green energy vision
│   ├── solutions.html # Compression products
│   ├── case-studies.html
│   ├── strengths.html
│   ├── contact.html
│   ├── css/styles.css # Design system
│   ├── js/main.js     # Interactions & animations
│   └── assets/        # Logos and images
├── assets/images/     # Brand assets (from production)
├── docs/              # Documentation
│   ├── branding.md
│   ├── site-map.md
│   └── content-inventory.md
├── server/            # Local dev server (Node.js/Express)
└── scripts/           # Startup & utility scripts
```

## Quick Start

### Start the Dev Server

```powershell
.\scripts\start-dev-server.ps1
```

Or manually:

```powershell
cd server
npm install
npm start
```

The site will be available at:
- **http://localhost:3080**
- **http://IMW666.enrginc.com:3080** (from other machines on the network)

### Stop the Server

Press `Ctrl+C` in the terminal, or:

```powershell
.\scripts\stop-dev-server.ps1
```

## Design Direction

The dev sandbox features a **completely overhauled modern design** while preserving IMW brand identity and content:

| Aspect | Production (imw.ca) | Dev Sandbox |
|--------|---------------------|-------------|
| Theme | Light, Elementor/Hub theme | Dark, industrial-modern |
| Fonts | Syne + Be Vietnam Pro | Plus Jakarta Sans + Inter |
| Accent | Blue (#181b31) | Electric cyan (#00d4ff) + green (#22c55e) |
| Layout | WordPress/Elementor | Custom HTML/CSS, card-based |
| Feel | Corporate brochure | Sleek manufacturing + clean energy |

## Branding Source

Official brand assets are maintained on the company network drive:

```
P:\Common\1. Sales & Marketing\01. Branding\
```

Local copies are synced to `assets/` in this repository. See [docs/branding.md](docs/branding.md) for the full brand reference including IMW 2023 guidelines and AltaStream parent company branding.

**Parent Company:** [AltaStream Energy Systems Inc.](https://altastream.com/)

- **URL:** https://imw.ca
- **CMS:** WordPress + Elementor
- **Theme:** Hub (Liquid Themes)
- Content inventory and branding details are in `docs/`

## Environment

| Item | Value |
|------|-------|
| Dev Machine | IMW666.enrginc.com |
| Server Port | 3080 |
| Node.js | v24+ |
| Python | 3.14+ (available, not required) |

## Next Steps

- [ ] Add production photography and product images
- [ ] Wire contact form to backend/email service
- [ ] Add individual case study detail pages
- [ ] Implement product portfolio PDF download
- [ ] Set up IIS reverse proxy on port 80 (optional)
- [ ] Compare designs with stakeholders before production migration
