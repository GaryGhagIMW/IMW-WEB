# Git Sync Workflow

## Repository

| Item | Value |
|------|-------|
| **Remote** | https://github.com/GaryGhagIMW/IMW-WEB-Private-REPO-Sync |
| **Dev branch** | `dev` — local HTML/CSS sandbox (`dev-site/`) |
| **Production branch** | `main` — reserved for WordPress/Elementor sync (future) |

## Branch Strategy

```
dev   → IMW666 local dev sandbox (HTML/CSS/JS, docs, assets)
main  → Production WordPress/Elementor exports (when ready)
```

## Daily Dev Workflow

```powershell
cd "I:\IT users\Gary Ghag\Notebook\Business Intelligence & Projects\IMW Web"

# Pull latest
git checkout dev
git pull origin dev

# After making changes
git add .
git status
git commit -m "Describe your change"
git push origin dev
```

## First-Time Setup (new machine)

```powershell
git clone -b dev https://github.com/GaryGhagIMW/IMW-WEB-Private-REPO-Sync.git "IMW Web"
cd "IMW Web"
cd server
npm install
cd ..
.\scripts\start-dev-server.ps1
```

## Future: WordPress / Elementor Sync

When production WordPress work begins:

1. Export theme/templates/assets from Elementor
2. Commit to `main` (or a `wordpress` branch)
3. Keep `dev` for sandbox experiments until ready to merge
