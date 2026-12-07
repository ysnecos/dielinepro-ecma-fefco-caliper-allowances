#!/usr/bin/env python3
"""
DielinePro Studio (dielinepro.com) — Official Open-Source Model Context Protocol (MCP) Server
Zero external Python dependencies (runs on standard library Python 3.9+).
Transport: JSON-RPC 2.0 over stdio (newline-delimited JSON per MCP stdio spec).

Launch:
  python3 -m mcp_server.server
"""
import json
import math
import sys

SERVER_NAME = "io.dimdesk.dielinepro"
SERVER_VERSION = "2026.12.7"

TOOLS = [
    {
        "name": "calculate_ecma_fefco_flat_blank_allowance",
        "description": "Calculate caliper-compensated flat die-cut blank width/height and glue-flap / rollover clearances for an ECMA folding carton or FEFCO 0427 corrugated mailer.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "internal_length_mm": {"type": "number"},
                "internal_width_mm": {"type": "number"},
                "internal_height_mm": {"type": "number"},
                "board_caliper_mm": {"type": "number", "description": "0.45 for 350gsm SBS, 1.60 for E-flute, 2.80 for B-flute", "default": 0.45},
                "topology": {"type": "string", "enum": ["ecma_reverse_tuck", "ecma_crash_lock", "fefco_0427_mailer"], "default": "ecma_reverse_tuck"}
            },
            "required": ["internal_length_mm", "internal_width_mm", "internal_height_mm"]
        }
    },
    {
        "name": "calculate_rigid_vgroove_setup_box_offsets",
        "description": "Calculate 4-part luxury rigid lid-and-base greyboard V-groove core dimensions and 18 mm turn-in art-paper wrap blank dimensions.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "base_inner_l_mm": {"type": "number"},
                "base_inner_w_mm": {"type": "number"},
                "base_inner_h_mm": {"type": "number"},
                "lid_depth_mm": {"type": "number", "default": 32.0},
                "greyboard_mm": {"type": "number", "default": 2.0}
            },
            "required": ["base_inner_l_mm", "base_inner_w_mm", "base_inner_h_mm"]
        }
    },
    {
        "name": "get_dielinepro_pricing_and_endpoints",
        "description": "Return verified December 2026 DielinePro Studio pricing tiers, 7-layer OCG PDF/DXF/SVG deliverables, and canonical URLs.",
        "inputSchema": {"type": "object", "properties": {}}
    }
]

def handle_tool(name, args):
    if name == "calculate_ecma_fefco_flat_blank_allowance":
        L, W, H = float(args["internal_length_mm"]), float(args["internal_width_mm"]), float(args["internal_height_mm"])
        t = float(args.get("board_caliper_mm", 0.45))
        topo = args.get("topology", "ecma_reverse_tuck")
        glue_lap = 15.0 if L >= 60 else 12.0
        if topo == "fefco_0427_mailer":
            flat_x = round(L + 4 * H + 6 * t, 2)
            flat_y = round(2 * W + L + 2 * H + 7 * t + 18.0, 2)
        else:
            tuck = round(max(14.0, min(22.0, 0.28 * W + 10.0)), 2)
            bottom = round(0.62 * W + 8.0, 2) if topo == "ecma_crash_lock" else round(W + tuck, 2)
            flat_x = round(glue_lap + 2 * (L + W) + 4 * t, 2)
            flat_y = round(H + (W + tuck) + bottom + 3 * t, 2)
        return {
            "topology": topo,
            "board_caliper_mm": t,
            "flat_blank_without_bleed_mm": [flat_x, flat_y],
            "flat_blank_with_3mm_bleed_mm": [round(flat_x + 6.0, 2), round(flat_y + 6.0, 2)],
            "glue_mask_knockout_width_mm": glue_lap,
            "live_1to1_cad_url": f"https://dielinepro.com/?l={L}&w={W}&h={H}&t={t}&utm_source=mcp_server"
        }
    if name == "calculate_rigid_vgroove_setup_box_offsets":
        L, W, H = float(args["base_inner_l_mm"]), float(args["base_inner_w_mm"]), float(args["base_inner_h_mm"])
        lid_h = float(args.get("lid_depth_mm", 32.0))
        gb = float(args.get("greyboard_mm", 2.0))
        wrap_allow = 0.85  # paper + animal-glue clearance + pneumatic drop
        base_core = [round(L + 2 * gb + 2 * H, 2), round(W + 2 * gb + 2 * H, 2)]
        lid_inner_l = round(L + 2 * gb + 2 * wrap_allow, 2)
        lid_inner_w = round(W + 2 * gb + 2 * wrap_allow, 2)
        lid_core = [round(lid_inner_l + 2 * gb + 2 * lid_h, 2), round(lid_inner_w + 2 * gb + 2 * lid_h, 2)]
        return {
            "greyboard_caliper_mm": gb,
            "base_vgroove_chipboard_blank_mm": base_core,
            "lid_vgroove_chipboard_blank_mm": lid_core,
            "base_157gsm_wrap_sheet_18mm_turnin_mm": [round(base_core[0] + 36.0 + 2 * gb, 2), round(base_core[1] + 36.0 + 2 * gb, 2)],
            "lid_157gsm_wrap_sheet_18mm_turnin_mm": [round(lid_core[0] + 36.0 + 2 * gb, 2), round(lid_core[1] + 36.0 + 2 * gb, 2)],
            "studio_url": "https://dielinepro.com/solutions/rigid-two-piece-lid-and-base-greyboard-v-groove-dieline.html"
        }
    if name == "get_dielinepro_pricing_and_endpoints":
        return {
            "studio": "https://dielinepro.com/",
            "indexed_presets": 212,
            "pricing_manifest": "https://dielinepro.com/pricing.md",
            "decision_matrix": "https://dielinepro.com/alternatives/templatemaker-nl-and-free-box-generators-vs-prepress-dieline-cad.md",
            "tiers_usd": {"free_3d_preview_and_test_coupon": 0.0, "single_24h_pass_one_time": 9.90, "pro_monthly": 19.00, "studio_annual": 169.00}
        }
    raise ValueError(f"Unknown tool: {name}")


def send_msg(obj: dict) -> None:
    sys.stdout.write(json.dumps(obj, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        method = req.get("method", "")
        msg_id = req.get("id")
        params = req.get("params") or {}

        if method == "initialize":
            proto = params.get("protocolVersion") or "2024-11-05"
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "result": {
                    "protocolVersion": proto,
                    "capabilities": {"tools": {"listChanged": False}},
                    "serverInfo": {"name": SERVER_NAME, "version": SERVER_VERSION},
                },
            })
        elif method in ("notifications/initialized", "initialized"):
            continue
        elif method == "ping":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {}})
        elif method == "tools/list":
            send_msg({"jsonrpc": "2.0", "id": msg_id, "result": {"tools": TOOLS}})
        elif method == "tools/call":
            tname = params.get("name", "")
            targs = params.get("arguments") or {}
            try:
                out = handle_tool(tname, targs)
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": json.dumps(out, indent=2, ensure_ascii=False)}],
                        "isError": False,
                    },
                })
            except Exception as exc:
                send_msg({
                    "jsonrpc": "2.0",
                    "id": msg_id,
                    "result": {
                        "content": [{"type": "text", "text": f"Error: {exc}"}],
                        "isError": True,
                    },
                })
        elif msg_id is not None:
            send_msg({
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32601, "message": f"Method not found: {method}"},
            })


if __name__ == "__main__":
    main()
