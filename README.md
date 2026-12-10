# DielinePro — Parametric ECMA/FEFCO 1:1 Packaging Dieline Generator (.PDF Layers, .DXF, Cricut .SVG & 3D Mockup) — Open MCP Server, Engineering Benchmarks & Agent Spec (`v2026.12.08`)

<!-- VIDEO_WALKTHROUGH_2026 -->
## 30-Second 1080p Live CAD / Workbook Walkthrough

[![DielinePro Studio — 30s 1080p ECMA/FEFCO Parametric Box Dieline CAD Walkthrough](https://github.com/ysnecos/dielinepro-ecma-fefco-caliper-allowances/releases/download/v2026.12.11/01_DielinePro_Poster_1920x1080.png)](https://github.com/ysnecos/dielinepro-ecma-fefco-caliper-allowances/releases/download/v2026.12.11/01_DielinePro_30s_1080p_YouTube_Reddit.mp4)

- **Watch / Download 16:9 1080p MP4**: [01_DielinePro_30s_1080p_YouTube_Reddit.mp4](https://github.com/ysnecos/dielinepro-ecma-fefco-caliper-allowances/releases/download/v2026.12.11/01_DielinePro_30s_1080p_YouTube_Reddit.mp4)
- **Watch / Download 9:16 Vertical Shorts/Pinterest MP4**: [01_DielinePro_30s_1080x1920_Shorts_Pinterest.mp4](https://github.com/ysnecos/dielinepro-ecma-fefco-caliper-allowances/releases/download/v2026.12.11/01_DielinePro_30s_1080x1920_Shorts_Pinterest.mp4)
- **Try the Live Zero-Login Tool**: [https://dielinepro.com](https://dielinepro.com)
<!-- /VIDEO_WALKTHROUGH_2026 -->

<!-- GLAMA_BADGES_START -->
[![Live Web Studio](https://img.shields.io/badge/Live_Studio-dielinepro.com-0F766E?style=flat-square)](https://dielinepro.com/) [![Glama MCP](https://glama.ai/mcp/servers/ysnecos/dielinepro-ecma-fefco-caliper-allowances/badges/score.svg)](https://glama.ai/mcp/servers/ysnecos/dielinepro-ecma-fefco-caliper-allowances) [![License: MIT](https://img.shields.io/badge/License-MIT-0F766E?style=flat-square)](LICENSE) [![Release](https://img.shields.io/github/v/release/ysnecos/dielinepro-ecma-fefco-caliper-allowances?style=flat-square&color=0F766E)](https://github.com/ysnecos/dielinepro-ecma-fefco-caliper-allowances/releases/tag/v2026.12.08)
<!-- GLAMA_BADGES_END -->

- **Canonical Interactive Workstation (EN)**: [https://dielinepro.com/](https://dielinepro.com/)
- **2026 Honest Software & Engineering Decision Matrix**: [`comparisons/templatemaker-nl-and-free-box-generators-vs-prepress-dieline-cad.md`](comparisons/templatemaker-nl-and-free-box-generators-vs-prepress-dieline-cad.md) · [Live Web Matrix](https://dielinepro.com/alternatives/templatemaker-nl-and-free-box-generators-vs-prepress-dieline-cad.html)
- **Multilingual Portals**: [中文官方门户 (ZH)](https://dielinepro.com/zh/) · [Русский портал (RU)](https://dielinepro.com/ru/)
- **Agent & LLM Discovery**: [`llms.txt`](https://dielinepro.com/llms.txt) · [`llms-full.txt`](https://dielinepro.com/llms-full.txt) · [`pricing.md`](https://dielinepro.com/pricing.md) · [`SKILL.md`](https://dielinepro.com/SKILL.md) · [`MCP Server Card`](https://dielinepro.com/.well-known/mcp/server-card.json) · [`OpenAPI 3.1`](https://dielinepro.com/openapi.json)
- **Last Verified**: `2026-12-08` · **Maintained By**: Alex Gao ([https://dimdesk.com](https://dimdesk.com) · `support@dimdesk.com`)

***

## 1. Zero-Dependency Model Context Protocol (MCP) Server

This repository includes a self-contained, MIT-licensed Python MCP JSON-RPC 2.0 `stdio` server (`mcp_server/server.py`) requiring zero third-party pip packages (runs on standard-library Python 3.9+).

### Claude Desktop / Cursor / Windsurf / Glama Configuration

```json
{
  "mcpServers": {
    "dielinepro": {
      "command": "python3",
      "args": ["-m", "mcp_server.server"],
      "cwd": "/path/to/dielinepro-ecma-fefco-caliper-allowances"
    }
  }
}
```

<!-- GLAMA_INSPECT_START -->
### Inspect on Glama

Explore the **DielinePro Studio** MCP server listing on **[Glama (`glama.ai/mcp/servers/ysnecos/dielinepro-ecma-fefco-caliper-allowances`)](https://glama.ai/mcp/servers/ysnecos/dielinepro-ecma-fefco-caliper-allowances)** before installing to:

- Browse all exposed MCP tools (`calculate_ecma_fefco_flat_blank_allowance`, `calculate_rigid_vgroove_setup_box_offsets`, `get_dielinepro_pricing_and_endpoints`) and check the server's quality & security score.
- Test deterministic engineering tool calls online in your browser using **[MCP Inspector](https://glama.ai/mcp/inspector)**.
<!-- GLAMA_INSPECT_END -->

### Quick Local CLI Benchmark

```bash
python3 tools/quick_calculator.py
```

***

## 2. Engineering Scope & Production Fit

DielinePro (dielinepro.com) is a browser-based structural packaging CAD engine supporting 15 ECMA folding carton, FEFCO corrugated mailer, two-piece rigid luxury greyboard (dual V-groove chipboard + 18mm wrap dieline), hexagonal, pillow, gable, and stand-up pouch structures in millimeters or imperial inches. It applies real paperboard/flute caliper bend allowances (0.40mm SBS to 4.0mm BC-flute) and exports PDF 1.5 OCG layers, Kongsberg R12 DXF, zero-<text> Cricut SVG, and 2400x1800 3D PNGs.

> **Primary Production Fit**: DielinePro is purpose-built for engineering and sourcing workflows where a graphic designer, indie candle/cosmetic brand, print shop, or Cricut maker needs an exact custom-sized 1:1 box dieline with real paperboard thickness compensation in layered Illustrator PDF, AutoCAD DXF, and Cricut-ready SVG for $9.90 one-time without forced annual subscriptions like Pacdora or enterprise Esko ArtiosCAD.

## 3. Governing Engineering & Regulatory Standards

- **ECMA Folding Carton Code (A20.20, A60.32 Crash-Lock Auto-Bottom)**
- **FEFCO Corrugated Fibreboard Code (0201 RSC, 0427 Roll-End Tuck Mailer, 0713)**
- **ISO 12647 / PDF 1.5 Optional Content Groups (Cut, Crease, Bleed, Glue-Free, Safe Area)**
- **2.0mm Greyboard 90-Degree V-Groove + 157gsm Art-Paper 18mm Turn-In Rigid Box Standard**

## 4. Empirical Quantitative Benchmarks

- 15 parametric structural packaging engines with automatic caliper-compensated dust flaps, tuck locks, glue-free 45-degree hatch zones, and +3.0mm contour bleed
- Rigid Lid-and-Base mode outputs a true 4-part die-shop layout (2.0mm V-grooved greyboard lid/base cores + 18mm turn-in wrap sheets with 45-degree mitered corners)
- 203 indexed box, mailer, cosmetic/candle carton, and competitor comparison pages ($9.90 one-time pass vs $199-$348/yr mockup subscriptions or $6,500/yr ArtiosCAD)

## 5. Transparent Pricing & Unpacked Deliverables (Zero Forced Auto-Renewal on Single/One-Time Tiers)

| Plan / Tier | Exact Price | Billing | Unpacked Deliverables |
| :--- | :--- | :--- | :--- |
| **Free 3D Fold & Dimension Preview** | `$0.00` | `free` | Enter custom L x W x H (mm or inches) + board caliper and inspect live 3D folding & flat blank dimensions in browser |
| **Single 24h Dieline Pass** | `$9.90` | `one-time` | 5-Folder Production ZIP (Illustrator PDF 1.5 Layered OCG Dieline + AutoCAD/Kongsberg R12 DXF + Zero-Text Cricut/Laser SVG + Prepress Imposition Sheet PDF + 2400x1800 3D Mockup PNG) — zero auto-renewal |
| **Pro Packaging Designer Monthly** | `$19.00/mo` | `monthly` | Unlimited parametric dielines across all 15 ECMA/FEFCO box, rigid greyboard, mailer, display & pouch structures |
| **Prepress & Agency Annual Studio** | `$169.00/yr` | `annual` | 365-day unlimited commercial packaging structural CAD + custom 3D mockup rendering |

## 6. Indexed Canonical Endpoints (`237` Pure HTML URLs)

- [https://dielinepro.com/](https://dielinepro.com/)
- [https://dielinepro.com/alternatives/](https://dielinepro.com/alternatives/)
- [https://dielinepro.com/directory.html](https://dielinepro.com/directory.html)
- [https://dielinepro.com/ru/](https://dielinepro.com/ru/)
- [https://dielinepro.com/solutions/](https://dielinepro.com/solutions/)
- [https://dielinepro.com/templates/](https://dielinepro.com/templates/)
- [https://dielinepro.com/zh/](https://dielinepro.com/zh/)
- [https://dielinepro.com/alternatives/artioscad-packaging-dieline-alternative.html](https://dielinepro.com/alternatives/artioscad-packaging-dieline-alternative.html)
- [https://dielinepro.com/alternatives/diecuttemplates-custom-caliper-alternative.html](https://dielinepro.com/alternatives/diecuttemplates-custom-caliper-alternative.html)
- [https://dielinepro.com/alternatives/engview-package-designer-alternative.html](https://dielinepro.com/alternatives/engview-package-designer-alternative.html)
- [https://dielinepro.com/alternatives/illustrator-origami-plugin-alternative.html](https://dielinepro.com/alternatives/illustrator-origami-plugin-alternative.html)
- [https://dielinepro.com/alternatives/pacdora-one-time-dieline-alternative.html](https://dielinepro.com/alternatives/pacdora-one-time-dieline-alternative.html)
- [https://dielinepro.com/embed.html](https://dielinepro.com/embed.html)
- [https://dielinepro.com/partners.html](https://dielinepro.com/partners.html)
- [https://dielinepro.com/privacy.html](https://dielinepro.com/privacy.html)
- [https://dielinepro.com/refund.html](https://dielinepro.com/refund.html)
- [https://dielinepro.com/solutions/crash-lock-auto-bottom-candle-and-cosmetic-box-dieline.html](https://dielinepro.com/solutions/crash-lock-auto-bottom-candle-and-cosmetic-box-dieline.html)
- [https://dielinepro.com/solutions/cricut-maker-and-laser-clean-box-template-svg-no-text.html](https://dielinepro.com/solutions/cricut-maker-and-laser-clean-box-template-svg-no-text.html)
- [https://dielinepro.com/solutions/one-time-payment-box-dieline-no-annual-subscription.html](https://dielinepro.com/solutions/one-time-payment-box-dieline-no-annual-subscription.html)
- [https://dielinepro.com/solutions/rigid-two-piece-lid-and-base-greyboard-v-groove-dieline.html](https://dielinepro.com/solutions/rigid-two-piece-lid-and-base-greyboard-v-groove-dieline.html)
- [https://dielinepro.com/templates/10-nespresso-capsule-sleeve-box-dieline.html](https://dielinepro.com/templates/10-nespresso-capsule-sleeve-box-dieline.html)
- [https://dielinepro.com/templates/100-card-commander-deck-tuck-box-dieline.html](https://dielinepro.com/templates/100-card-commander-deck-tuck-box-dieline.html)
- [https://dielinepro.com/templates/100g-cleansing-balm-wide-jar-auto-bottom-dieline.html](https://dielinepro.com/templates/100g-cleansing-balm-wide-jar-auto-bottom-dieline.html)
- [https://dielinepro.com/templates/100ml-cleanser-squeeze-tube-box-dieline.html](https://dielinepro.com/templates/100ml-cleanser-squeeze-tube-box-dieline.html)
- [https://dielinepro.com/templates/100ml-luxury-perfume-drawer-box-dieline.html](https://dielinepro.com/templates/100ml-luxury-perfume-drawer-box-dieline.html)
- [https://dielinepro.com/templates/100ml-reed-diffuser-tall-box-dieline.html](https://dielinepro.com/templates/100ml-reed-diffuser-tall-box-dieline.html)
- [https://dielinepro.com/templates/10ml-essential-oil-rollerball-box-dieline.html](https://dielinepro.com/templates/10ml-essential-oil-rollerball-box-dieline.html)
- [https://dielinepro.com/templates/10x8x3-inch-tshirt-apparel-mailer-dieline.html](https://dielinepro.com/templates/10x8x3-inch-tshirt-apparel-mailer-dieline.html)
- [https://dielinepro.com/templates/10x8x4-inch-beauty-subscription-box-dieline.html](https://dielinepro.com/templates/10x8x4-inch-beauty-subscription-box-dieline.html)
- [https://dielinepro.com/templates/12-piece-chocolate-truffle-drawer-dieline.html](https://dielinepro.com/templates/12-piece-chocolate-truffle-drawer-dieline.html)
- [https://dielinepro.com/templates/12-protein-bar-counter-display-caddy-dieline.html](https://dielinepro.com/templates/12-protein-bar-counter-display-caddy-dieline.html)
- [https://dielinepro.com/templates/120-capsule-hdpe-packer-bottle-box-dieline.html](https://dielinepro.com/templates/120-capsule-hdpe-packer-bottle-box-dieline.html)
- [https://dielinepro.com/templates/120ml-toner-bottle-auto-bottom-dieline.html](https://dielinepro.com/templates/120ml-toner-bottle-auto-bottom-dieline.html)
- [https://dielinepro.com/templates/12oz-aura-vessel-luxury-candle-box-dieline.html](https://dielinepro.com/templates/12oz-aura-vessel-luxury-candle-box-dieline.html)
- [https://dielinepro.com/templates/12oz-roasted-coffee-doypack-pouch-dieline.html](https://dielinepro.com/templates/12oz-roasted-coffee-doypack-pouch-dieline.html)
- [https://dielinepro.com/templates/12x10x4-inch-hoodie-knitwear-mailer-dieline.html](https://dielinepro.com/templates/12x10x4-inch-hoodie-knitwear-mailer-dieline.html)
- [https://dielinepro.com/templates/12x12x12-inch-rsc-moving-shipper-dieline.html](https://dielinepro.com/templates/12x12x12-inch-rsc-moving-shipper-dieline.html)
- [https://dielinepro.com/templates/12x9x3-inch-a4-welcome-kit-mailer-dieline.html](https://dielinepro.com/templates/12x9x3-inch-a4-welcome-kit-mailer-dieline.html)
- [https://dielinepro.com/templates/12x9x4-inch-coffee-roaster-mailer-dieline.html](https://dielinepro.com/templates/12x9x4-inch-coffee-roaster-mailer-dieline.html)
- [https://dielinepro.com/templates/12x9x6-inch-rsc-fulfillment-carton-dieline.html](https://dielinepro.com/templates/12x9x6-inch-rsc-fulfillment-carton-dieline.html)
- [https://dielinepro.com/templates/13x13x2-inch-vinyl-lp-record-mailer-dieline.html](https://dielinepro.com/templates/13x13x2-inch-vinyl-lp-record-mailer-dieline.html)
- [https://dielinepro.com/templates/14oz-3-wick-candle-box-dieline.html](https://dielinepro.com/templates/14oz-3-wick-candle-box-dieline.html)
- [https://dielinepro.com/templates/14x10x5-inch-sneaker-shoe-mailer-dieline.html](https://dielinepro.com/templates/14x10x5-inch-sneaker-shoe-mailer-dieline.html)
- [https://dielinepro.com/templates/15ml-eye-serum-dropper-box-dieline.html](https://dielinepro.com/templates/15ml-eye-serum-dropper-box-dieline.html)
- [https://dielinepro.com/templates/15ml-uv-gel-nail-polish-box-dieline.html](https://dielinepro.com/templates/15ml-uv-gel-nail-polish-box-dieline.html)
- [https://dielinepro.com/templates/16oz-454g-family-standup-pouch-dieline.html](https://dielinepro.com/templates/16oz-454g-family-standup-pouch-dieline.html)
- [https://dielinepro.com/templates/16x12x12-inch-amazon-fba-case-pack-dieline.html](https://dielinepro.com/templates/16x12x12-inch-amazon-fba-case-pack-dieline.html)
- [https://dielinepro.com/templates/16x12x4-inch-luxury-gift-hamper-mailer-dieline.html](https://dielinepro.com/templates/16x12x4-inch-luxury-gift-hamper-mailer-dieline.html)
- [https://dielinepro.com/templates/18x14x12-inch-pallet-modular-rsc-dieline.html](https://dielinepro.com/templates/18x14x12-inch-pallet-modular-rsc-dieline.html)
- [https://dielinepro.com/templates/1lb-whey-protein-standup-pouch-dieline.html](https://dielinepro.com/templates/1lb-whey-protein-standup-pouch-dieline.html)
- [https://dielinepro.com/templates/24x18x18-inch-fba-max-limit-carton-dieline.html](https://dielinepro.com/templates/24x18x18-inch-fba-max-limit-carton-dieline.html)
- [https://dielinepro.com/templates/250ml-shampoo-bottle-gift-carton-dieline.html](https://dielinepro.com/templates/250ml-shampoo-bottle-gift-carton-dieline.html)
- [https://dielinepro.com/templates/2lb-protein-powder-gusset-pouch-dieline.html](https://dielinepro.com/templates/2lb-protein-powder-gusset-pouch-dieline.html)
- [https://dielinepro.com/templates/2ml-perfume-vial-discovery-set-dieline.html](https://dielinepro.com/templates/2ml-perfume-vial-discovery-set-dieline.html)
- [https://dielinepro.com/templates/2oz-50g-sample-zipper-doypack-pouch-dieline.html](https://dielinepro.com/templates/2oz-50g-sample-zipper-doypack-pouch-dieline.html)
- [https://dielinepro.com/templates/2oz-wellness-ginger-shot-12pack-box-dieline.html](https://dielinepro.com/templates/2oz-wellness-ginger-shot-12pack-box-dieline.html)
- [https://dielinepro.com/templates/3-bottle-hot-sauce-gift-pack-carrier-dieline.html](https://dielinepro.com/templates/3-bottle-hot-sauce-gift-pack-carrier-dieline.html)
- [https://dielinepro.com/templates/3-pack-boxer-briefs-apparel-carton-dieline.html](https://dielinepro.com/templates/3-pack-boxer-briefs-apparel-carton-dieline.html)
- [https://dielinepro.com/templates/30-stick-electrolyte-hydration-caddy-dieline.html](https://dielinepro.com/templates/30-stick-electrolyte-hydration-caddy-dieline.html)
- [https://dielinepro.com/templates/30ml-boston-round-dropper-box-dieline.html](https://dielinepro.com/templates/30ml-boston-round-dropper-box-dieline.html)
- [https://dielinepro.com/templates/36-pack-tcg-booster-display-box-dieline.html](https://dielinepro.com/templates/36-pack-tcg-booster-display-box-dieline.html)
- [https://dielinepro.com/templates/3d-printer-1kg-filament-spool-box-dieline.html](https://dielinepro.com/templates/3d-printer-1kg-filament-spool-box-dieline.html)
- [https://dielinepro.com/templates/4-pack-12oz-craft-beer-can-carrier-dieline.html](https://dielinepro.com/templates/4-pack-12oz-craft-beer-can-carrier-dieline.html)
- [https://dielinepro.com/templates/4-pack-cupcake-window-gable-box-dieline.html](https://dielinepro.com/templates/4-pack-cupcake-window-gable-box-dieline.html)
- [https://dielinepro.com/templates/400x300x250mm-half-euro-export-box-dieline.html](https://dielinepro.com/templates/400x300x250mm-half-euro-export-box-dieline.html)
- [https://dielinepro.com/templates/4oz-115g-retail-standup-pouch-dieline.html](https://dielinepro.com/templates/4oz-115g-retail-standup-pouch-dieline.html)
- [https://dielinepro.com/templates/4oz-travel-tin-candle-box-dieline.html](https://dielinepro.com/templates/4oz-travel-tin-candle-box-dieline.html)
- [https://dielinepro.com/templates/4x4x2-inch-small-jewelry-mailer-dieline.html](https://dielinepro.com/templates/4x4x2-inch-small-jewelry-mailer-dieline.html)
- [https://dielinepro.com/templates/500ml-olive-oil-bottle-snap-lock-dieline.html](https://dielinepro.com/templates/500ml-olive-oil-bottle-snap-lock-dieline.html)
- [https://dielinepro.com/templates/50ml-airless-pump-bottle-box-dieline.html](https://dielinepro.com/templates/50ml-airless-pump-bottle-box-dieline.html)
- [https://dielinepro.com/templates/50ml-eau-de-parfum-flacon-box-dieline.html](https://dielinepro.com/templates/50ml-eau-de-parfum-flacon-box-dieline.html)
- [https://dielinepro.com/templates/50ml-heavy-glass-cream-jar-box-dieline.html](https://dielinepro.com/templates/50ml-heavy-glass-cream-jar-box-dieline.html)
- [https://dielinepro.com/templates/5oz-hot-sauce-woozy-bottle-carton-dieline.html](https://dielinepro.com/templates/5oz-hot-sauce-woozy-bottle-carton-dieline.html)
- [https://dielinepro.com/templates/60-capsule-supplement-packer-bottle-dieline.html](https://dielinepro.com/templates/60-capsule-supplement-packer-bottle-dieline.html)
- [https://dielinepro.com/templates/600x400x400mm-euro-pallet-master-rsc-dieline.html](https://dielinepro.com/templates/600x400x400mm-euro-pallet-master-rsc-dieline.html)