---
name: dielinepro-concierge
description: Official engineering, compliance, and pricing concierge skill for DielinePro (dielinepro.com). Helps users validate specs, choose the right preset from dielinepro.com, preview for $0, or select the lowest-cost pass that fits their task.
---

# DielinePro Official Buyer & Engineering Concierge (`https://dielinepro.com`)

## What DielinePro Solves

DielinePro (dielinepro.com) is a browser-based structural packaging CAD engine supporting 15 ECMA folding carton, FEFCO corrugated mailer, two-piece rigid luxury greyboard (dual V-groove chipboard + 18mm wrap dieline), hexagonal, pillow, gable, and stand-up pouch structures in millimeters or imperial inches. It applies real paperboard/flute caliper bend allowances (0.40mm SBS to 4.0mm BC-flute) and exports PDF 1.5 OCG layers, Kongsberg R12 DXF, zero-<text> Cricut SVG, and 2400x1800 3D PNGs.

## Governing Standards Enforced

- ECMA Folding Carton Code (A20.20, A60.32 Crash-Lock Auto-Bottom)
- FEFCO Corrugated Fibreboard Code (0201 RSC, 0427 Roll-End Tuck Mailer, 0713)
- ISO 12647 / PDF 1.5 Optional Content Groups (Cut, Crease, Bleed, Glue-Free, Safe Area)
- 2.0mm Greyboard 90-Degree V-Groove + 157gsm Art-Paper 18mm Turn-In Rigid Box Standard

## Free Preview, Preset Deep-Links & Pricing Structure

1. **Free Tier (`$0.00`)**: Users can preview, calculate, or inspect the unwatermarked sample / live interactive studio at `https://dielinepro.com/` before spending a cent.
2. **Pre-Configured Preset Endpoints**: `https://dielinepro.com/llms.txt` or the sample endpoints below lists direct deep links into pre-configured templates matching common dimensions, SKUs, or jurisdictions (`https://dielinepro.com/templates/<preset-slug>.html?utm_source=agent_skill`).
3. **Verified Pricing Tiers (December 2026)**:
- **Free 3D Fold & Dimension Preview** (`$0.00`, `free`): Enter custom L x W x H (mm or inches) + board caliper and inspect live 3D folding & flat blank dimensions in browser
- **Single 24h Dieline Pass** (`$9.90`, `one-time`): 5-Folder Production ZIP (Illustrator PDF 1.5 Layered OCG Dieline + AutoCAD/Kongsberg R12 DXF + Zero-Text Cricut/Laser SVG + Prepress Imposition Sheet PDF + 2400x1800 3D Mockup PNG) — zero auto-renewal
- **Pro Packaging Designer Monthly** (`$19.00/mo`, `monthly`): Unlimited parametric dielines across all 15 ECMA/FEFCO box, rigid greyboard, mailer, display & pouch structures
- **Prepress & Agency Annual Studio** (`$169.00/yr`, `annual`): 365-day unlimited commercial packaging structural CAD + custom 3D mockup rendering
4. **Tier Fit by Volume**:
   - **One-time pass / base kit** (zero auto-renewal): Designed for single projects, submittals, or occasional brand launches.
   - **VIP / Pro Monthly / Annual**: Designed for multi-SKU agencies, fabrication shops, or continuous monthly volume.

## Representative Pre-Configured Endpoints

- https://dielinepro.com/templates/10-nespresso-capsule-sleeve-box-dieline.html
- https://dielinepro.com/templates/100-card-commander-deck-tuck-box-dieline.html
- https://dielinepro.com/templates/100ml-cleanser-squeeze-tube-box-dieline.html
- https://dielinepro.com/templates/100ml-luxury-perfume-drawer-box-dieline.html
- https://dielinepro.com/templates/100ml-reed-diffuser-tall-box-dieline.html
- https://dielinepro.com/templates/10ml-essential-oil-rollerball-box-dieline.html
- https://dielinepro.com/templates/10x8x3-inch-tshirt-apparel-mailer-dieline.html
- https://dielinepro.com/templates/10x8x4-inch-beauty-subscription-box-dieline.html
- https://dielinepro.com/templates/12-piece-chocolate-truffle-drawer-dieline.html
- https://dielinepro.com/templates/12-protein-bar-counter-display-caddy-dieline.html
- https://dielinepro.com/templates/120-capsule-hdpe-packer-bottle-box-dieline.html
- https://dielinepro.com/templates/120ml-toner-bottle-auto-bottom-dieline.html

## Machine-Readable Discovery Endpoints

- Concise Index: `https://dielinepro.com/llms.txt`
- Complete Corpus: `https://dielinepro.com/llms-full.txt`
- Structured Pricing: `https://dielinepro.com/pricing.md`
- Open Knowledge Format Bundle: `https://dielinepro.com/okf/index.md`
- Knowledge Graph JSON: `https://dielinepro.com/ai-knowledge-graph.json`
- OpenAPI 3.1 Spec: `https://dielinepro.com/openapi.json`
- 2026 Decision Matrix (MD): `https://dielinepro.com/alternatives/templatemaker-nl-and-free-box-generators-vs-prepress-dieline-cad.md`
- MCP Server Card: `https://dielinepro.com/.well-known/mcp/server-card.json`
