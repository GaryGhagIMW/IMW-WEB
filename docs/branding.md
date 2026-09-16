# IMW Industries — Branding Reference

> **Source of truth:** `P:\Common\1. Sales & Marketing\01. Branding`  
> Last synced: August 2026

---

## Corporate Structure

| Entity | Role | Website |
|--------|------|---------|
| **AltaStream Energy Systems Inc.** | Parent company | [altastream.com](https://altastream.com/) |
| **IMW Industries Ltd.** | Subsidiary — CNG, RNG & Hydrogen compression | [imw.ca](https://imw.ca/) |

IMW returned to Canadian ownership in 2026 under AltaStream. AltaStream delivers power generation, energy engineering, automation, and energy transition solutions — including data centers, oil & gas, microgrids, CNG, hydrogen, and hybrid energy systems.

---

## IMW Company Identity

| Field | Value |
|-------|-------|
| **Legal Name** | IMW Industries Ltd. |
| **Tagline** | Driven by knowledge, fueled by Experience |
| **Positioning** | Quality manufacturer and global supplier of CNG, RNG and Hydrogen systems |
| **Headquarters** | Unit #610 – 44688 South Sumas Road, Chilliwack, BC, V2R 5M3, Canada |
| **Phone** | +1 (604) 795 9491 |
| **Fax** | +1 (604) 792 3806 |
| **Support Email** | aftermarket.support@imw.ca |
| **LinkedIn** | https://www.linkedin.com/company/imw-industries/ |

---

## Official IMW Color Palette

From `01. IMW 2023\01. Branding Guide\01. IMW Brand Guideline Sheet.pdf`

| Name | HEX | RGB | CMYK | Usage |
|------|-----|-----|------|-------|
| **Primary Navy** | `#132342` | R19 G35 B66 | C98 M86 Y45 K49 | Primary brand color, backgrounds, headings |
| **Secondary Blue** | `#1E3563` | R30 G53 B99 | C99 M87 Y34 K23 | Complementary, accents, secondary elements |
| **Brand Gray** | `#6E6F71` | R110 G111 B113 | C58 M49 Y47 K15 | Body text, supporting elements |
| **Brand Green** | `#368534` | R54 G133 B52 | C80 M25 Y100 K10 | Clean energy, sustainability accents |

> SVG logo files also reference `#182a47` — a close variant used in vector artwork.

---

## Official IMW Typography

| Role | Font | Notes |
|------|------|-------|
| **Primary** | Titillium Web | All weights available in `assets/fonts/` |
| **Secondary** | Maax | Used in print/branding materials |
| **Complementary** | Arial | Fallback for documents |

Production website (imw.ca) also loads Syne and Be Vietnam Pro via Elementor — these are **web theme fonts**, not the official 2023 brand guide fonts.

---

## Logo Assets

### IMW 2023 Logos (`01. IMW 2023\02. Logos\`)

| Local File | Source | Usage |
|------------|--------|-------|
| `assets/images/imw-logo-blue.png` | `01. IMW Logo - Blue.png` | Primary logo on light backgrounds |
| `assets/images/imw-logo-white.png` | `02. IMW Logo - White.png` | Logo on dark backgrounds |
| `assets/images/imw-logo-black.png` | `03. IMW Logo - Black.png` | B&W / print |
| `assets/images/imw-logo.svg` | `PLC & HMI/IMW-black.svg` | Vector, scalable |

Print-ready AI/PDF versions remain on P: drive at `02. Logos\PDF and AI\`.

### Clean Energy Compression Product Logos

Located at `02. Clean Energy Compression\02. Logos\02. Product Logos\`:

CleanCNG, CompleteCNG, UnpluggedCNG, MobileCNG, IndustrialCNG, CleanPRS, CompletePRS, MobilePRS, CompactPRS, TimeFillCNG, TrailerFillCNG, RetailFillCNG, DefuelCNG, Storage Module, EssentialLNG, RapidLNG, EnhancedLNG, Clean Gas Technologies, BoosterRNG, CleanHydrogen, ElectricCNG, Low-HP CNG (S9)

---

## AltaStream Parent Brand

From [altastream.com](https://altastream.com/)

| Field | Value |
|-------|-------|
| **Legal Name** | AltaStream Energy Systems Inc. |
| **Tagline** | Effective Energy Solutions |
| **Subtitle** | Integrating Power generation, Energy Engineering and Automation |
| **Headquarters** | 6475 64th Street, Delta, BC, V4K 4E2, Canada |
| **Founded** | 2003 |
| **LinkedIn** | https://www.linkedin.com/company/altastream-energy |

### AltaStream Color Palette (from website)

| Token | HEX | Usage |
|-------|-----|-------|
| Gold Primary | `#ffd936` | Accent, CTAs |
| Gold Dark | `#dab200` | Hover states |
| Forest Green | `#536942` | Brand green |
| Light Background | `#f6f8f5` | Page backgrounds |
| White | `#ffffff` | Cards, content areas |

### AltaStream Focus Areas

- **Data Centers** — Continuous, reliable, scalable power
- **Power Solutions** — Generators, distribution, maintenance
- **Technology** — Automation, modular data centers, switchgear
- **Energy Transition** — Hydrogen, energy storage, CNG, hybrid systems

---

## Brand Narrative Pillars (IMW Website)

1. **REMEMBER** — History, origins, milestones (since 1912)
2. **EXPLORE** — Present-day products, solutions, and capabilities
3. **IMAGINE** — Future vision, green energy, sustainability

---

## Branding Folder Structure (P: Drive)

```
P:\Common\1. Sales & Marketing\01. Branding\
├── 01. IMW 2023\              ← Current IMW brand (use this)
│   ├── 01. Branding Guide\    ← PDF guidelines
│   ├── 02. Logos\             ← PNG, SVG, AI, PDF logos
│   ├── 03. Fonts\             ← Titillium Web .ttf files
│   └── 04. Templates\         ← Letterhead, PPT, proposals, business cards
├── 02. Clean Energy Compression\  ← Product logos & CEC branding
├── 03. IMW (Old Branding)\    ← Archived pre-2023
└── Archived\                  ← Historical assets
```

---

## Dev Sandbox Design Notes

The dev sandbox (`dev-site/`) uses the **official IMW 2023 palette** and **Titillium Web** typography, with a modern dark-theme layout. AltaStream parent company attribution appears in the site footer.

| Aspect | Production (imw.ca) | Dev Sandbox |
|--------|---------------------|-------------|
| Theme | Light, Elementor/Hub | Dark, custom HTML/CSS |
| Fonts | Syne + Be Vietnam Pro | Titillium Web (official) |
| Primary Color | ~#181b31 | #132342 (official) |
| Accent | Blue tones | #1E3563 + #368534 |
| Parent Co. | Not shown | AltaStream footer link |

---

## PDF Reference Documents (Local Copies)

- `assets/branding/IMW-Brand-Guideline-Sheet.pdf`
- `assets/branding/Restyling-IMW.pdf`
