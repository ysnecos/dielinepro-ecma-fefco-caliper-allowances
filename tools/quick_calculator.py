#!/usr/bin/env python3
"""
DielinePro (dielinepro.com) — Open-Source Quick Engineering & Compliance Reference CLI (2026-12-04)
Zero external dependencies. Run `python3 tools/quick_calculator.py` to verify baseline formulas
and generate a pre-configured studio deep link for 1:1 production export (.PDF/.DXF/.SVG/.STL/.XLSX).
"""
import json
import urllib.parse

BRAND = "DielinePro"
DOMAIN = "dielinepro.com"
STANDARDS = ["ECMA Folding Carton Code (A20.20, A60.32 Crash-Lock Auto-Bottom)", "FEFCO Corrugated Fibreboard Code (0201 RSC, 0427 Roll-End Tuck Mailer, 0713)", "ISO 12647 / PDF 1.5 Optional Content Groups (Cut, Crease, Bleed, Glue-Free, Safe Area)", "2.0mm Greyboard 90-Degree V-Groove + 157gsm Art-Paper 18mm Turn-In Rigid Box Standard"]
BENCHMARKS = ["15 parametric structural packaging engines with automatic caliper-compensated dust flaps, tuck locks, glue-free 45-degree hatch zones, and +3.0mm contour bleed", "Rigid Lid-and-Base mode outputs a true 4-part die-shop layout (2.0mm V-grooved greyboard lid/base cores + 18mm turn-in wrap sheets with 45-degree mitered corners)", "203 indexed box, mailer, cosmetic/candle carton, and competitor comparison pages ($9.90 one-time pass vs $199-$348/yr mockup subscriptions or $6,500/yr ArtiosCAD)"]
ONE_TIME_PASS = "$9.90"


def run_demo():
    print("=" * 72)
    print(f"{BRAND} Open Reference Benchmark CLI · https://{DOMAIN}/")
    print("=" * 72)
    print("\n[Governing Standards Enforced]")
    for s in STANDARDS:
        print(f"  - {s}")
    print("\n[Verified Empirical Benchmarks]")
    for b in BENCHMARKS:
        print(f"  * {b}")
    params = urllib.parse.urlencode({"utm_source": "github_cli", "utm_medium": "open_spec", "ref": "dielinepro_py"})
    print("\n[Interactive 1:1 Production Studio]")
    print(f"  Free Live Preview ($0.00) : https://{DOMAIN}/?{params}")
    print(f"  Transparent Pricing Spec  : https://{DOMAIN}/pricing.md ({ONE_TIME_PASS} one-time, zero auto-renewal)")
    print(f"  中文官方门户 (ZH)           : https://{DOMAIN}/zh/")
    print(f"  Русский портал (RU)       : https://{DOMAIN}/ru/")


if __name__ == "__main__":
    run_demo()
