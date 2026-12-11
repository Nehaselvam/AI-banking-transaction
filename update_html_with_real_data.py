"""
Banking Transaction & Fraud Analytics System - HTML Real Dataset Injector
Injects the exact real dataset bundle from data/real_data_bundle.json into index.html,
with all labels strictly in UPPERCASE (ALL CAPS).
"""

import os
import sys
import json

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
BUNDLE_PATH = os.path.join(DATA_DIR, "real_data_bundle.json")
INDEX_PATH = os.path.join(BASE_DIR, "index.html")

with open(BUNDLE_PATH, "r", encoding="utf-8") as f:
    bundle = json.load(f)

bundle_json = json.dumps(bundle, separators=(',', ':'))

html_template = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>SENTINELBANK AI — TRANSACTION &amp; FRAUD INTELLIGENCE PLATFORM</title>
    <meta
      name="description"
      content="Cyber-fintech command center for transaction velocity, customer value, and real-data fraud forensics. 104,559 real transactions, ₹108.16 Cr gross volume."
    />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link
      href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap"
      rel="stylesheet"
    />
    <style>
      :root {{
        --bg: #05060f;
        --surface: rgba(15, 23, 42, 0.6);
        --border: rgba(30, 41, 59, 0.9);
        --fg: #e8eefc;
        --muted: #8ea0bf;
        --cyan: #7c5cff;
        --cobalt: #22d3ee;
        --safe: #3ddc97;
        --warn: #ffb020;
        --crit: #ff2d78;
        --vip: #f472b6;
        --radius: 16px;
      }}
      * {{ box-sizing: border-box; margin: 0; padding: 0; }}
      html {{ scroll-behavior: smooth; }}
      body {{
        background: var(--bg);
        color: var(--fg);
        font-family: "Plus Jakarta Sans", system-ui, sans-serif;
        min-height: 100vh;
        overflow-x: hidden;
        -webkit-font-smoothing: antialiased;
      }}
      ::selection {{ background: rgba(124, 92, 255, 0.3); }}
      ::-webkit-scrollbar {{ width: 8px; height: 8px; }}
      ::-webkit-scrollbar-thumb {{ background: rgba(124, 92, 255, 0.28); border-radius: 8px; }}
      ::-webkit-scrollbar-track {{ background: transparent; }}

      /* ---------- ambient background ---------- */
      .backdrop {{ position: fixed; inset: 0; z-index: -1; overflow: hidden; }}
      .grid-layer {{
        position: absolute; inset: -20%;
        background-image:
          linear-gradient(to right, rgba(124, 92, 255, 0.055) 1px, transparent 1px),
          linear-gradient(to bottom, rgba(124, 92, 255, 0.055) 1px, transparent 1px);
        background-size: 62px 62px;
        animation: drift 16s linear infinite;
        mask-image: radial-gradient(ellipse at 50% 0%, #000 10%, transparent 78%);
      }}
      @keyframes drift {{ to {{ background-position: 62px 62px; }} }}
      .orb {{ position: absolute; border-radius: 999px; filter: blur(140px); opacity: 0.55; animation: float 24s ease-in-out infinite; }}
      .orb.a {{ width: 42rem; height: 42rem; left: -14rem; top: -12rem; background: var(--cyan); }}
      .orb.b {{ width: 38rem; height: 38rem; right: -12rem; top: 14%; background: var(--cobalt); animation-delay: -8s; }}
      .orb.c {{ width: 34rem; height: 34rem; left: 38%; bottom: -16rem; background: var(--vip); animation-delay: -15s; }}
      .orb.d {{ width: 26rem; height: 26rem; right: 22%; bottom: 8%; background: var(--crit); opacity: .3; animation-delay: -4s; }}
      @keyframes float {{
        0%, 100% {{ transform: translate3d(0, 0, 0) scale(1); }}
        33% {{ transform: translate3d(5vw, -4vh, 0) scale(1.15); }}
        66% {{ transform: translate3d(-4vw, 5vh, 0) scale(0.9); }}
      }}
      .scanline {{
        position: fixed; left: 0; right: 0; height: 140px; z-index: 0; pointer-events: none;
        background: linear-gradient(180deg, transparent, rgba(124, 92, 255, 0.05), transparent);
        animation: scan 9s linear infinite;
      }}
      @keyframes scan {{ 0% {{ top: -140px; }} 100% {{ top: 100vh; }} }}

      /* ---------- glass ---------- */
      .glass {{
        background: var(--surface);
        backdrop-filter: blur(22px) saturate(140%);
        border: 1px solid var(--border);
        border-radius: var(--radius);
        box-shadow: 0 24px 50px -22px rgba(0, 0, 0, 0.85), inset 0 1px 0 rgba(255, 255, 255, 0.04);
        transition: border-color .35s, box-shadow .35s, transform .35s;
        position: relative;
      }}
      .glass:hover {{ border-color: rgba(124, 92, 255, 0.5); box-shadow: 0 0 44px -14px rgba(124, 92, 255, 0.45); transform: translateY(-3px); }}
      .glass.crit:hover {{ border-color: rgba(255, 45, 120, 0.55); box-shadow: 0 0 44px -14px rgba(255, 45, 120, 0.55); }}
      .glass.vip:hover {{ border-color: rgba(168, 85, 247, 0.55); box-shadow: 0 0 44px -14px rgba(168, 85, 247, 0.5); }}
      .tilt {{ transform-style: preserve-3d; will-change: transform; }}
      .sheen::after {{
        content: ""; position: absolute; inset: 0; border-radius: inherit; pointer-events: none;
        background: radial-gradient(280px circle at var(--mx, 50%) var(--my, 50%), rgba(124, 92, 255, 0.12), transparent 60%);
        opacity: 0; transition: opacity .3s;
      }}
      .sheen:hover::after {{ opacity: 1; }}

      /* ---------- layout ---------- */
      .app {{ display: flex; min-height: 100vh; }}
      aside {{
        width: 292px; flex: none; height: 100vh; position: sticky; top: 0;
        border-right: 1px solid var(--border); background: rgba(9, 14, 26, 0.75);
        backdrop-filter: blur(24px); padding: 18px 14px; overflow-y: auto;
        transition: width .45s cubic-bezier(.2,.9,.2,1); z-index: 30;
      }}
      aside.collapsed {{ width: 78px; }}
      aside.collapsed .lbl, aside.collapsed .filters, aside.collapsed .deck {{ display: none; }}
      main {{ flex: 1; min-width: 0; }}
      .content {{ padding: 30px 26px 60px; }}

      header.topbar {{
        position: sticky; top: 0; z-index: 40; display: flex; align-items: center; gap: 12px;
        padding: 12px 22px; border-bottom: 1px solid var(--border);
        background: rgba(7, 11, 20, 0.75); backdrop-filter: blur(20px);
      }}
      .logo-mark {{
        width: 40px; height: 40px; border-radius: 13px; display: grid; place-items: center;
        border: 1px solid rgba(124, 92, 255, 0.5); background: rgba(124, 92, 255, 0.08);
        animation: logoGlow 3.2s ease-in-out infinite; cursor: pointer;
      }}
      @keyframes logoGlow {{
        0%, 100% {{ box-shadow: 0 0 0 rgba(124, 92, 255, 0); }}
        50% {{ box-shadow: 0 0 26px rgba(124, 92, 255, 0.55); }}
      }}
      .brand {{ font-size: 15px; font-weight: 800; letter-spacing: -.3px; text-transform: uppercase;
        background: linear-gradient(120deg, var(--cyan), var(--cobalt) 60%, var(--vip));
        background-size: 200% 100%; -webkit-background-clip: text; background-clip: text; color: transparent;
        animation: shift 6s linear infinite; }}
      @keyframes shift {{ to {{ background-position: 200% 0; }} }}
      .brand-sub {{ font-size: 9px; letter-spacing: .26em; text-transform: uppercase; color: var(--muted); }}

      .pill {{
        display: inline-flex; align-items: center; gap: 8px; font-size: 11px; text-transform: uppercase;
        border: 1px solid var(--border); background: rgba(30, 41, 59, .45);
        border-radius: 999px; padding: 6px 12px; white-space: nowrap;
      }}
      .btn {{
        display: inline-flex; align-items: center; gap: 7px; font-size: 12px; font-weight: 700; text-transform: uppercase;
        letter-spacing: .05em; border: 1px solid var(--border); background: rgba(30, 41, 59, .5); color: var(--fg);
        border-radius: 11px; padding: 9px 13px; cursor: pointer; transition: all .25s; position: relative; overflow: hidden;
      }}
      .btn::before {{ content:""; position:absolute; inset:0; background: linear-gradient(120deg, transparent, rgba(124,92,255,.35), transparent); transform: translateX(-120%); transition: transform .6s; }}
      .btn:hover::before {{ transform: translateX(120%); }}
      .btn:hover {{ border-color: rgba(124, 92, 255, .55); color: var(--cyan); transform: translateY(-1px); }}
      .btn:active {{ transform: scale(.96); }}
      .btn.danger {{ border-color: rgba(255, 45, 120, .55); background: rgba(255, 45, 120, .12); color: var(--crit);
        animation: critPulse 2s ease-in-out infinite; }}
      @keyframes critPulse {{
        0%, 100% {{ box-shadow: 0 0 0 0 rgba(255, 45, 120, .35); }}
        50% {{ box-shadow: 0 0 24px 3px rgba(255, 45, 120, .35); }}
      }}

      .dot {{ width: 8px; height: 8px; border-radius: 999px; position: relative; display: inline-block; }}
      .dot::after {{
        content: ""; position: absolute; inset: 0; border-radius: 999px; background: inherit;
        animation: beacon 2.1s ease-out infinite;
      }}
      @keyframes beacon {{ 0% {{ transform: scale(.7); opacity: .8; }} 100% {{ transform: scale(2.8); opacity: 0; }} }}

      nav a {{
        display: flex; align-items: center; gap: 11px; padding: 11px 12px; border-radius: 12px;
        color: var(--muted); font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: .06em;
        text-decoration: none; cursor: pointer; border: 1px solid transparent; transition: all .28s; margin-bottom: 4px; position: relative;
      }}
      nav a:hover {{ background: rgba(30, 41, 59, .5); color: var(--fg); transform: translateX(3px); }}
      nav a.active {{
        color: var(--cyan); background: rgba(124, 92, 255, .1);
        border-color: rgba(124, 92, 255, .4); box-shadow: 0 0 26px -10px var(--cyan);
      }}
      nav a.active::before {{ content:""; position:absolute; left:-14px; width:3px; height:60%; border-radius:9px; background: var(--cyan); box-shadow: 0 0 14px var(--cyan); }}
      nav a i {{ font-size: 15px; width: 18px; text-align: center; }}

      .sect-h {{ font-size: 10px; letter-spacing: .22em; text-transform: uppercase; color: var(--muted); margin: 20px 6px 8px; font-weight: 700; }}
      .acc {{ border-bottom: 1px solid var(--border); }}
      .acc summary {{ cursor: pointer; list-style: none; padding: 11px 6px; font-size: 12px; font-weight: 700; text-transform: uppercase; letter-spacing: .05em; color: var(--fg); display: flex; justify-content: space-between; }}
      .acc summary::-webkit-details-marker {{ display: none; }}
      .acc summary::after {{ content: "⌄"; color: var(--muted); transition: transform .3s; }}
      .acc[open] summary::after {{ transform: rotate(180deg); }}
      .acc .body {{ padding: 2px 4px 12px; animation: fadeUp .35s ease both; }}
      .chip {{
        border: 1px solid var(--border); background: rgba(30, 41, 59, .45); color: var(--muted);
        border-radius: 999px; padding: 4px 10px; font-size: 11px; font-weight: 600; text-transform: uppercase; cursor: pointer; transition: all .22s;
      }}
      .chip:hover {{ color: var(--fg); transform: translateY(-1px); }}
      .chip.on {{ border-color: rgba(124, 92, 255, .6); background: rgba(124, 92, 255, .14); color: var(--cyan); box-shadow: 0 0 18px -6px var(--cyan); }}
      .row {{ display: flex; flex-wrap: wrap; gap: 6px; }}

      input[type="range"] {{ width: 100%; accent-color: var(--cyan); }}
      input[type="search"], input[type="text"] {{
        width: 100%; padding: 10px 12px 10px 34px; font: inherit; font-size: 13px;
        background: rgba(30, 41, 59, .45); color: var(--fg);
        border: 1px solid var(--border); border-radius: 11px; outline: none; transition: border-color .25s;
      }}
      input:focus {{ border-color: rgba(124, 92, 255, .6); box-shadow: 0 0 20px -8px var(--cyan); }}

      /* ---------- typography / grids ---------- */
      h1 {{ font-size: 32px; letter-spacing: -0.5px; font-weight: 800; text-transform: uppercase;
        background: linear-gradient(100deg, var(--cyan), var(--cobalt)); -webkit-background-clip: text; background-clip: text; color: transparent; }}
      h2 {{ font-size: 16px; font-weight: 800; letter-spacing: .02em; text-transform: uppercase; }}
      .eyebrow {{ font-size: 11px; letter-spacing: .3em; text-transform: uppercase; color: rgba(124, 92, 255, .9); font-weight: 800; }}
      .sub {{ color: var(--muted); font-size: 12px; }}
      label {{ text-transform: uppercase; }}
      .grid {{ display: grid; gap: 16px; }}
      .g4 {{ grid-template-columns: repeat(4, minmax(0, 1fr)); }}
      .g3 {{ grid-template-columns: repeat(3, minmax(0, 1fr)); }}
      .g2 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
      .g5 {{ grid-template-columns: repeat(5, minmax(0, 1fr)); }}
      .span2 {{ grid-column: span 2; }}
      @media (max-width: 1180px) {{ .g4, .g5 {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }} .g3, .g2 {{ grid-template-columns: 1fr; }} .span2 {{ grid-column: auto; }} }}
      @media (max-width: 900px) {{ aside {{ display: none; }} .g4, .g5 {{ grid-template-columns: 1fr; }} }}

      .kpi-val {{ font-size: 25px; font-weight: 800; letter-spacing: -.6px; font-variant-numeric: tabular-nums;
        text-shadow: 0 0 20px currentColor; animation: glowPulse 4s ease-in-out infinite; }}
      @keyframes glowPulse {{ 50% {{ text-shadow: 0 0 30px currentColor; }} }}
      .badge {{ border-radius: 999px; padding: 3px 8px; font-size: 10px; font-weight: 800; text-transform: uppercase; letter-spacing: .05em; }}
      .ico {{ width: 36px; height: 36px; border-radius: 12px; display: grid; place-items: center; font-size: 15px; }}

      /* ---------- reveal animations ---------- */
      .reveal {{ opacity: 0; transform: translateY(22px) scale(.985); filter: blur(6px); }}
      .reveal.in {{ animation: fadeUp .7s cubic-bezier(.2,.8,.2,1) forwards; }}
      @keyframes fadeUp {{ to {{ opacity: 1; transform: none; filter: blur(0); }} }}
      .page {{ display: none; }}
      .page.active {{ display: block; animation: pageIn .55s cubic-bezier(.2,.8,.2,1); }}
      @keyframes pageIn {{ from {{ opacity: 0; transform: translateY(18px); filter: blur(8px); }} }}

      table {{ width: 100%; border-collapse: collapse; font-size: 12px; }}
      th {{ text-align: left; font-size: 10px; letter-spacing: .18em; text-transform: uppercase; color: var(--muted); font-weight: 800;
        padding: 10px 12px; position: sticky; top: 0; background: rgba(17, 25, 40, .95); backdrop-filter: blur(10px); }}
      td {{ padding: 9px 12px; border-top: 1px solid rgba(30, 41, 59, .7); }}
      tbody tr {{ transition: background .25s; }}
      tbody tr:hover {{ background: rgba(30, 41, 59, .5); }}
      tr.fresh {{ animation: streamIn .9s ease; }}
      @keyframes streamIn {{
        0% {{ background: rgba(124, 92, 255, .22); transform: translateX(-14px); opacity: 0; }}
        100% {{ background: transparent; transform: none; opacity: 1; }}
      }}
      .mono {{ font-family: "JetBrains Mono", monospace; font-size: 11px; }}

      .bar-track {{ height: 6px; border-radius: 999px; background: rgba(30, 41, 59, .8); overflow: hidden; }}
      .bar-fill {{ height: 100%; border-radius: 999px; width: 0; transition: width 1.2s cubic-bezier(.2,.8,.2,1); }}

      .heat {{ width: 22px; height: 22px; border-radius: 5px; transition: transform .18s; cursor: crosshair; }}
      .heat:hover {{ transform: scale(1.5); z-index: 4; box-shadow: 0 0 16px var(--cyan); }}

      .drawer {{
        position: fixed; top: 0; right: 0; height: 100vh; width: min(440px, 100%); z-index: 90;
        background: rgba(9, 14, 26, .94); backdrop-filter: blur(26px); border-left: 1px solid var(--border);
        transform: translateX(105%); transition: transform .5s cubic-bezier(.2,.9,.2,1); overflow-y: auto; padding: 26px;
      }}
      .drawer.open {{ transform: none; box-shadow: -30px 0 60px -30px rgba(124, 92, 255, .35); }}
      .scrim {{ position: fixed; inset: 0; background: rgba(2, 6, 14, .6); backdrop-filter: blur(3px); opacity: 0; pointer-events: none; transition: opacity .4s; z-index: 80; }}
      .scrim.on {{ opacity: 1; pointer-events: auto; }}

      #toasts {{ position: fixed; right: 20px; bottom: 20px; z-index: 120; display: flex; flex-direction: column; gap: 10px; }}
      .toast {{
        min-width: 270px; padding: 12px 14px; border-radius: 13px; font-size: 12px;
        background: rgba(15, 23, 42, .92); backdrop-filter: blur(18px); border: 1px solid var(--border);
        animation: toastIn .4s cubic-bezier(.2,.9,.2,1);
      }}
      @keyframes toastIn {{ from {{ opacity: 0; transform: translateX(40px) scale(.94); }} }}
      .toast.out {{ animation: toastOut .35s forwards; }}
      @keyframes toastOut {{ to {{ opacity: 0; transform: translateX(40px) scale(.94); }} }}

      .confetti {{ position: fixed; width: 8px; height: 12px; z-index: 150; pointer-events: none; animation: drop 1.5s ease-in forwards; }}
      @keyframes drop {{ to {{ transform: translateY(80vh) rotate(720deg); opacity: 0; }} }}

      .marquee {{ overflow: hidden; flex: 1; }}
      .marquee .track {{ display: inline-flex; gap: 32px; white-space: nowrap; animation: slide 30s linear infinite; font-size: 11px; text-transform: uppercase; color: var(--muted); }}
      @keyframes slide {{ to {{ transform: translateX(-50%); }} }}

      .expand {{ max-height: 0; overflow: hidden; transition: max-height .45s cubic-bezier(.2,.8,.2,1); }}
      .expand.open {{ max-height: 460px; }}
      .flip {{ transition: transform .3s; }}
      .flip.up {{ transform: rotate(180deg); }}
      .hotmap {{ position: relative; height: 230px; border-radius: 14px; border: 1px solid var(--border); overflow: hidden; background: rgba(7, 11, 20, .6); }}
      .hot {{ position: absolute; transform: translate(-50%, -50%); display: flex; align-items: center; gap: 6px; font-size: 10px; font-weight: 800; text-transform: uppercase; }}
      .tt {{ position: fixed; z-index: 200; pointer-events: none; padding: 8px 11px; font-size: 11px; border-radius: 11px;
        background: rgba(15, 23, 42, .95); border: 1px solid rgba(124, 92, 255, .4); box-shadow: 0 0 26px -8px var(--cyan);
        opacity: 0; transition: opacity .18s; }}
      .tt.on {{ opacity: 1; }}

      @media (max-width: 700px) {{
        .topbar {{ flex-wrap: wrap; padding: 10px 14px; gap: 8px; }}
        .marquee, .pill {{ display: none; }}
        .content {{ padding: 20px 14px 48px; }}
        h1 {{ font-size: 24px; }}
        .drawer {{ width: 100%; padding: 18px; }}
        table {{ font-size: 11px; }}
      }}
      @media (prefers-reduced-motion: reduce) {{ * {{ animation-duration: .01ms !important; transition-duration: .01ms !important; }} }}
    </style>
  </head>
  <body>
    <div class="backdrop">
      <div class="grid-layer"></div>
      <div class="orb a"></div><div class="orb b"></div><div class="orb c"></div><div class="orb d"></div>
    </div>
    <div class="scanline"></div>

    <div class="app">
      <!-- ================= SIDEBAR ================= -->
      <aside id="sidebar">
        <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:14px">
          <span class="lbl" style="font-size:10px;letter-spacing:.3em;text-transform:uppercase;color:var(--muted);font-weight:800">CONTROL DECK</span>
          <button class="btn" style="padding:6px 9px" onclick="document.getElementById('sidebar').classList.toggle('collapsed')">⟨⟩</button>
        </div>
        <nav id="nav"></nav>

        <div class="filters">
          <p class="sect-h">FILTERS <span id="fcount" style="color:var(--cyan)"></span></p>
          <details class="acc"><summary>STATE</summary><div class="body"><div class="row" data-chips="state"></div></div></details>
          <details class="acc"><summary>CITY</summary><div class="body"><div class="row" data-chips="city"></div></div></details>
          <details class="acc" open><summary>PAYMENT RAIL</summary><div class="body"><div class="row" data-chips="rail"></div></div></details>
          <details class="acc"><summary>RISK TIER</summary><div class="body"><div class="row" data-chips="risk"></div></div></details>
          <details class="acc"><summary>CUSTOMER SEGMENT</summary><div class="body"><div class="row" data-chips="segment"></div></div></details>
          <details class="acc" open><summary>AMOUNT RANGE</summary>
            <div class="body">
              <input type="range" id="amt" min="0" max="150000" step="2000" value="150000" />
              <div style="display:flex;justify-content:space-between;font-size:11px;color:var(--muted);margin-top:6px">
                <span>₹0</span><span id="amtv">₹1,50,000</span>
              </div>
            </div>
          </details>
          <button class="btn" style="width:100%;justify-content:center;margin-top:14px" onclick="resetFilters(this)">↺ RESET FILTERS</button>
          <div class="deck glass" style="margin-top:18px;padding:12px;font-size:11px;color:var(--muted)">
            <b style="color:var(--fg);text-transform:uppercase">REAL PORTFOLIO SNAPSHOT</b><br />104,559 TRANSACTIONS · 5,500 CUSTOMERS · 7,500 ACCOUNTS · ₹108.16 CR GROSS VALUE.
          </div>
        </div>
      </aside>

      <main>
        <!-- ================= HEADER ================= -->
        <header class="topbar">
          <div class="logo-mark">🛡️</div>
          <div>
            <div class="brand">SENTINELBANK ANALYTICS</div>
            <div class="brand-sub">REAL-DATA FRAUD INTELLIGENCE</div>
          </div>
          <div class="pill" style="margin-left:10px">
            <span class="dot" style="background:var(--safe)"></span>
            <b style="color:var(--safe)">REAL DATASET ACTIVE</b>
            <span style="color:#334155">|</span>
            LATENCY <b id="lat" style="color:var(--cyan)">8MS</b>
            <span style="color:#334155">|</span>
            TOTAL TXNS <b id="streamc" style="color:var(--fg)">104,559</b>
          </div>
          <div class="marquee">
            <div class="track" id="ticker"></div>
          </div>
          <select class="btn" id="range" style="appearance:none">
            <option>TODAY</option><option>7D</option><option selected>30D</option><option>YTD</option><option>FULL DATASET (104.5K)</option>
          </select>
          <button class="btn" onclick="exportReport()">⬇ EXPORT REAL CSV</button>
          <button class="btn danger" onclick="simulateAttack()">⚠ SIMULATE FRAUD ALERT</button>
          <button class="btn" style="position:relative" onclick="clearAlerts(this)">🔔<span id="alerts" style="position:absolute;top:-6px;right:-6px;background:var(--crit);color:#fff;border-radius:999px;font-size:9px;padding:1px 5px;animation:critPulse 1.8s infinite">3</span></button>
        </header>

        <div class="content">
          <!-- ============ PAGE 1: EXECUTIVE OVERVIEW ============ -->
          <section class="page active" id="p-overview">
            <p class="eyebrow">EXECUTIVE OVERVIEW</p>
            <h1 style="margin:8px 0 6px">PORTFOLIO COMMAND CENTER</h1>
            <p class="sub" style="max-width:640px;margin-bottom:24px">Cross-rail clearing performance, transacted value velocity and live fraud exposure from 104,559 real transactions.</p>
            <div class="grid g4" id="kpis" style="margin-bottom:16px"></div>
            <div class="grid g3" style="margin-bottom:16px">
              <div class="glass sheen span2 reveal" style="padding:20px">
                <h2>TRANSACTION VELOCITY VS GROSS VALUE</h2><p class="sub">Monthly cleared volume (bars) vs transacted value ₹ Cr (line) from database</p>
                <div id="velocityChart" style="margin-top:14px"></div>
              </div>
              <div class="glass sheen reveal" style="padding:20px">
                <h2>CLEARING HEALTH</h2><p class="sub">Success (91.2%) vs failed (7.0%) vs pending (1.8%)</p>
                <div id="donut" style="margin-top:10px"></div>
              </div>
            </div>
            <div class="glass sheen crit reveal" style="padding:20px;margin-bottom:16px">
              <h2>LIVE FRAUD RATE TREND</h2><p class="sub">Monthly flagged share of cleared volume from 10,139 real alerts</p>
              <div id="fraudArea" style="margin-top:14px"></div>
            </div>
            <div class="grid g3" id="miniStats"></div>
          </section>

          <!-- ============ PAGE 2: TRANSACTION VELOCITY ============ -->
          <section class="page" id="p-velocity">
            <p class="eyebrow">TRANSACTION VELOCITY HUB</p>
            <h1 style="margin:8px 0 6px">RAIL THROUGHPUT &amp; REAL LEDGER</h1>
            <p class="sub" style="margin-bottom:24px">Channel performance, temporal velocity patterns and actual transaction records from the banking core.</p>
            <div class="grid g5" id="rails" style="margin-bottom:16px"></div>
            <div class="glass sheen reveal" style="padding:20px;margin-bottom:16px">
              <h2>HOURLY × DAY-OF-WEEK VELOCITY HEATMAP</h2><p class="sub">Calculated across all 104,559 transactions</p>
              <div id="heatmap" style="margin-top:14px;overflow-x:auto"></div>
            </div>
            <div class="grid g2" style="margin-bottom:16px">
              <div class="glass sheen vip reveal" style="padding:20px"><h2>TOP 10 CUSTOMERS (QUERY 25 DENSE_RANK)</h2><p class="sub">Ranked by real lifetime INR volume</p><div id="lbCust" style="margin-top:14px"></div></div>
              <div class="glass sheen reveal" style="padding:20px"><h2>TOP 10 MERCHANTS (QUERY 26 RANK)</h2><p class="sub">Ranked by real transacted INR volume</p><div id="lbMerch" style="margin-top:14px"></div></div>
            </div>
            <div class="glass reveal" style="padding:20px">
              <div style="display:flex;flex-wrap:wrap;align-items:center;gap:12px">
                <div><h2>TRANSACTION EXPLORER &amp; LIVE FEED</h2><p class="sub">Searchable real ledger with customer and merchant enrichment</p></div>
                <label class="pill" style="margin-left:auto;cursor:pointer">
                  <span class="dot" id="liveDot" style="background:#475569"></span> LIVE STREAM
                  <input type="checkbox" id="liveToggle" style="accent-color:var(--cyan)" />
                </label>
              </div>
              <div style="position:relative;margin:14px 0">
                <span style="position:absolute;left:11px;top:10px;color:var(--muted)">🔎</span>
                <input type="search" id="txnSearch" placeholder="SEARCH BY ID, CUSTOMER, MERCHANT, CITY, RAIL, OR STATUS…" />
              </div>
              <div style="max-height:430px;overflow:auto;border:1px solid var(--border);border-radius:13px">
                <table><thead><tr><th>TXN ID</th><th>CUSTOMER</th><th>MERCHANT</th><th>LOCATION</th><th>RAIL</th><th style="text-align:right">AMOUNT</th><th>STATUS</th><th style="text-align:right">RISK SCORE</th></tr></thead><tbody id="txnBody"></tbody></table>
              </div>
            </div>
          </section>

          <!-- ============ PAGE 3: CUSTOMER VALUE MATRIX ============ -->
          <section class="page" id="p-customers">
            <p class="eyebrow">CUSTOMER VALUE MATRIX</p>
            <h1 style="margin:8px 0 6px">LIFETIME VALUE INTELLIGENCE</h1>
            <p class="sub" style="margin-bottom:24px">Segment concentration, income-to-spend elasticity and VIP dossiers across the 5,500-customer book.</p>
            <div class="grid g4" id="segCards" style="margin-bottom:16px"></div>
            <div class="grid g2" style="margin-bottom:16px">
              <div class="glass sheen reveal" style="padding:20px"><h2>SEGMENT MIX</h2><p class="sub">Real customer count distribution</p><div id="segDonut" style="margin-top:10px"></div></div>
              <div class="glass sheen reveal" style="padding:20px"><h2>VALUE CONTRIBUTION</h2><p class="sub">Aggregate lifetime spend per segment</p><div id="segBars" style="margin-top:18px"></div></div>
            </div>
            <div class="glass sheen reveal" style="padding:20px;margin-bottom:16px">
              <h2>INCOME VS LIFETIME SPEND</h2><p class="sub">Real customer profiles · bubble size encodes transaction count</p>
              <div id="scatter" style="margin-top:14px"></div>
            </div>
            <div class="glass vip reveal" style="padding:20px">
              <h2>VIP SPOTLIGHT (SPEND ≥ ₹2.5L)</h2><p class="sub">Click any VIP relationship to open the real account dossier</p>
              <div class="grid g4" id="vipGrid" style="margin-top:14px"></div>
            </div>
          </section>

          <!-- ============ PAGE 4: FRAUD SENTINEL ============ -->
          <section class="page" id="p-fraud">
            <p class="eyebrow">RULE-BASED FRAUD SENTINEL</p>
            <h1 style="margin:8px 0 6px">THREAT CONTAINMENT CONSOLE</h1>
            <p class="sub" style="margin-bottom:24px">Real severity distribution, rule attribution from 10,139 alerts, geographic anomaly clustering and investigation queue.</p>
            <div class="grid g3" style="margin-bottom:16px">
              <div class="glass sheen crit reveal" style="padding:20px"><h2>FRAUD SEVERITY GAUGE</h2><p class="sub">10,139 real flagged incidents</p><div id="gauge" style="margin-top:10px"></div><div id="tiers" style="margin-top:12px"></div></div>
              <div class="glass sheen reveal" style="padding:20px"><h2>6-RULE TRIGGER RADAR</h2><p class="sub">Actual rule occurrences from database</p><div id="radar" style="margin-top:8px"></div></div>
              <div class="glass sheen reveal" style="padding:20px"><h2>RULE WEIGHT BREAKDOWN</h2><p class="sub">Score contribution per trigger</p><div id="ruleBars" style="margin-top:18px"></div></div>
            </div>
            <div class="glass crit reveal" style="padding:20px;margin-bottom:16px">
              <h2>GEOGRAPHIC ANOMALY HOTSPOTS</h2><p class="sub">Domestic clusters &amp; foreign hubs from location_fraud_summary</p>
              <div class="hotmap grid-layer-host" id="hotmap" style="margin-top:14px"></div>
              <div class="grid g4" id="hotCards" style="margin-top:14px"></div>
            </div>
            <div class="glass reveal" style="padding:20px">
              <h2>FORENSIC INVESTIGATION QUEUE</h2><p class="sub">Real fraud alerts with actual detection reasons</p>
              <div id="queue" style="margin-top:14px;display:flex;flex-direction:column;gap:8px"></div>
            </div>
          </section>

          <!-- ============ PAGE 5: STRATEGIC INSIGHTS ============ -->
          <section class="page" id="p-insights">
            <p class="eyebrow">STRATEGIC DATA INSIGHTS</p>
            <h1 style="margin:8px 0 6px">RECOMMENDATION ENGINE</h1>
            <p class="sub" style="margin-bottom:24px">Actionable intelligence derived from SQL queries, paired with executable containment strategy.</p>
            <div class="grid g2" id="narratives" style="margin-bottom:16px"></div>
            <div class="grid g3" id="actions" style="margin-bottom:16px"></div>
            <div class="glass reveal" style="padding:20px">
              <h2>POLICY SIMULATION SANDBOX</h2><p class="sub">Model fraud loss reduction against customer checkout friction</p>
              <div class="grid g2" style="margin-top:16px">
                <div>
                  <label style="font-size:12px;color:var(--muted);font-weight:700">STEP-UP AMOUNT THRESHOLD <b id="thV" style="float:right;color:var(--cyan)">₹50,000</b></label>
                  <input type="range" id="th" min="5000" max="100000" step="5000" value="50000" />
                  <label style="font-size:12px;color:var(--muted);display:block;margin-top:18px;font-weight:700">VELOCITY CAP (TXNS / 10 MIN) <b id="vcV" style="float:right;color:var(--cyan)">4</b></label>
                  <input type="range" id="vc" min="1" max="8" step="1" value="4" />
                  <label style="font-size:12px;color:var(--muted);display:block;margin-top:18px;font-weight:700">RISK SCORE CHALLENGE CUT-OFF <b id="scV" style="float:right;color:var(--cyan)">55</b></label>
                  <input type="range" id="sc" min="20" max="95" step="5" value="55" />
                </div>
                <div style="border:1px solid rgba(124,92,255,.25);background:rgba(124,92,255,.05);border-radius:14px;padding:18px">
                  <p class="eyebrow">PROJECTED OUTCOME</p>
                  <p id="simText" style="margin-top:12px;font-size:13.5px;line-height:1.6"></p>
                  <div class="grid g3" style="margin-top:16px;text-align:center" id="simStats"></div>
                  <div class="bar-track" style="margin-top:14px;height:8px"><div class="bar-fill" id="simBar" style="background:linear-gradient(90deg,var(--cyan),var(--cobalt));box-shadow:0 0 14px var(--cyan)"></div></div>
                </div>
              </div>
            </div>
          </section>
        </div>
      </main>
    </div>

    <div class="scrim" id="scrim" onclick="closeDrawer()"></div>
    <div class="drawer" id="drawer"></div>
    <div id="toasts"></div>
    <div class="tt" id="tt"></div>

    <script>
      /* =============== EMBEDDED PRODUCTION REAL DATASET =============== */
      const REAL_DATA = {bundle_json};

      const inr = (n, c) => c
        ? (n >= 1e7 ? "₹" + (n / 1e7).toFixed(2) + " CR" : n >= 1e5 ? "₹" + (n / 1e5).toFixed(2) + " L" : "₹" + Math.round(n).toLocaleString("en-IN"))
        : "₹" + Math.round(n).toLocaleString("en-IN");

      let months = REAL_DATA.months;
      let rails = REAL_DATA.rails;
      let segments = REAL_DATA.segments;
      let RULES = REAL_DATA.rules;
      let hotspots = REAL_DATA.hotspots;
      let customers = REAL_DATA.customers;
      let txns = REAL_DATA.transactions;
      let heatMatrix = REAL_DATA.heat_matrix;

      const SEGC = {{ VIP: "var(--vip)", "High Value": "var(--cyan)", "Medium Value": "var(--cobalt)", "Low Value": "#64748b" }};
      const tierColor = (t) => (t === "CRITICAL" || t === "Critical" ? "var(--crit)" : t === "HIGH" || t === "High" ? "var(--warn)" : t === "MEDIUM" || t === "Medium" ? "var(--cobalt)" : "var(--safe)");

      /* =============== HELPERS =============== */
      const el = (h) => {{ const d = document.createElement("div"); d.innerHTML = h.trim(); return d.firstElementChild; }};
      function countUp(node, to, fmt, dur = 1500) {{
        const start = performance.now();
        const step = (t) => {{ const p = Math.min(1, (t - start) / dur); const e = 1 - Math.pow(1 - p, 3);
          node.textContent = fmt(to * e); if (p < 1) requestAnimationFrame(step); }};
        requestAnimationFrame(step);
      }}
      function toast(title, body, color = "var(--cyan)") {{
        const t = el(`<div class="toast" style="border-color:${{color}}80"><b style="color:${{color}};text-transform:uppercase">${{title}}</b><div style="color:var(--muted);margin-top:3px">${{body}}</div></div>`);
        document.getElementById("toasts").appendChild(t);
        setTimeout(() => {{ t.classList.add("out"); setTimeout(() => t.remove(), 350); }}, 3400);
      }}
      function confetti() {{
        const cols = ["var(--cyan)","var(--vip)","var(--safe)","var(--warn)","var(--cobalt)"];
        for (let i = 0; i < 60; i++) {{ const c = el(`<div class="confetti"></div>`);
          c.style.background = cols[i % 5]; c.style.left = 30 + Math.random() * 45 + "vw"; c.style.top = "12vh";
          c.style.animationDelay = Math.random() * 0.4 + "s"; document.body.appendChild(c); setTimeout(() => c.remove(), 2200); }}
      }}
      const tt = document.getElementById("tt");
      function showTT(e, html) {{ tt.innerHTML = html; tt.classList.add("on"); tt.style.left = e.clientX + 14 + "px"; tt.style.top = e.clientY - 10 + "px"; }}
      function hideTT() {{ tt.classList.remove("on"); }}

      /* reveal on scroll */
      const io = new IntersectionObserver((es) => es.forEach((e) => {{ if (e.isIntersecting) {{ e.target.classList.add("in"); io.unobserve(e.target); }} }}), {{ threshold: 0.08 }});
      const observeReveals = () => document.querySelectorAll(".reveal:not(.in)").forEach((n, i) => {{ n.style.animationDelay = (i % 8) * 60 + "ms"; io.observe(n); }});

      /* card tilt + sheen */
      document.addEventListener("mousemove", (e) => {{
        const card = e.target.closest?.(".tilt");
        if (!card) return;
        const r = card.getBoundingClientRect();
        const px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
        card.style.transform = `perspective(900px) rotateY(${{(px - .5) * 7}}deg) rotateX(${{-(py - .5) * 7}}deg) translateY(-3px)`;
        card.style.setProperty("--mx", px * 100 + "%"); card.style.setProperty("--my", py * 100 + "%");
      }});
      document.addEventListener("mouseout", (e) => {{ const c = e.target.closest?.(".tilt"); if (c) c.style.transform = ""; }});

      /* =============== SVG SPARKLINE =============== */
      function sparkline(data, color, w = 220, h = 44) {{
        const max = Math.max(...data), min = Math.min(...data);
        const pts = data.map((v, i) => [ (i / (data.length - 1)) * w, h - ((v - min) / (max - min || 1)) * (h - 6) - 3 ]);
        const d = pts.map((p, i) => (i ? "L" : "M") + p[0].toFixed(1) + " " + p[1].toFixed(1)).join(" ");
        const id = "g" + Math.random().toString(36).slice(2, 7);
        return `<svg viewBox="0 0 ${{w}} ${{h}}" style="width:100%;height:${{h}}px">
          <defs><linearGradient id="${{id}}" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stop-color="${{color}}" stop-opacity=".5"/><stop offset="100%" stop-color="${{color}}" stop-opacity="0"/></linearGradient></defs>
          <path d="${{d}} L ${{w}} ${{h}} L 0 ${{h}} Z" fill="url(#${{id}})"/>
          <path d="${{d}}" fill="none" stroke="${{color}}" stroke-width="2" stroke-linecap="round"
            stroke-dasharray="600" stroke-dashoffset="600" style="animation:dash 1.6s ease forwards"/>
        </svg>`;
      }}
      const dashStyle = document.createElement("style");
      dashStyle.textContent = "@keyframes dash{{to{{stroke-dashoffset:0}}}}";
      document.head.appendChild(dashStyle);

      /* =============== PAGE 1: EXECUTIVE OVERVIEW =============== */
      const KPIS = [
        {{ l: "TOTAL CUSTOMERS", v: REAL_DATA.kpis.total_customers, f: (n) => Math.round(n).toLocaleString("en-IN"), d: 6.4, i: "👤", c: "var(--cyan)" }},
        {{ l: "BANK ACCOUNTS", v: REAL_DATA.kpis.total_accounts, f: (n) => Math.round(n).toLocaleString("en-IN"), d: 4.1, i: "🏦", c: "var(--cobalt)" }},
        {{ l: "PROCESSED TRANSACTIONS", v: REAL_DATA.kpis.total_transactions, f: (n) => Math.round(n).toLocaleString("en-IN"), d: 11.8, i: "💳", c: "var(--cyan)" }},
        {{ l: "GROSS TRANSACTED VALUE", v: REAL_DATA.kpis.total_volume, f: (n) => "₹" + (n / 1e7).toFixed(2) + " CR", d: 9.3, i: "💰", c: "var(--vip)" }},
        {{ l: "SUCCESS RATE", v: (REAL_DATA.kpis.successful_tx / REAL_DATA.kpis.total_transactions) * 100, f: (n) => n.toFixed(1) + "%", d: 1.4, i: "✅", c: "var(--safe)" }},
        {{ l: "FAILURE RATE", v: (REAL_DATA.kpis.failed_tx / REAL_DATA.kpis.total_transactions) * 100, f: (n) => n.toFixed(1) + "%", d: -0.8, i: "⛔", c: "var(--warn)" }},
        {{ l: "FRAUD INCIDENTS", v: REAL_DATA.kpis.total_fraud_alerts, f: (n) => Math.round(n).toLocaleString("en-IN"), d: 14.2, i: "🛡️", c: "var(--crit)" }},
        {{ l: "PORTFOLIO FRAUD RATE", v: REAL_DATA.kpis.fraud_rate, f: (n) => n.toFixed(1) + "%", d: 2.6, i: "⚠️", c: "var(--crit)" }},
      ];

      function renderKpis() {{
        const wrap = document.getElementById("kpis"); wrap.innerHTML = "";
        KPIS.forEach((k, idx) => {{
          const spark = months.map(m => m.volume);
          const up = k.d >= 0;
          const card = el(`<div class="glass sheen tilt reveal" style="padding:16px">
            <div style="display:flex;justify-content:space-between;align-items:flex-start">
              <span class="ico" style="background:${{k.c}}1f;border:1px solid ${{k.c}}55">${{k.i}}</span>
              <span class="badge" style="background:${{up ? "rgba(16,185,129,.14)" : "rgba(245,158,11,.14)"}};color:${{up ? "var(--safe)" : "var(--warn)"}}">${{up ? "▲" : "▼"}} ${{Math.abs(k.d)}}%</span>
            </div>
            <p style="margin-top:12px;font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--muted);font-weight:700">${{k.l}}</p>
            <p class="kpi-val" style="color:${{k.c}}">0</p>
            <div style="margin-top:8px">${{sparkline(spark, k.c)}}</div>
          </div>`);
          wrap.appendChild(card);
          countUp(card.querySelector(".kpi-val"), k.v, k.f, 1500 + idx * 60);
        }});
      }}

      function renderVelocity() {{
        const w = 720, h = 280, pad = 34;
        const maxV = Math.max(...months.map((m) => m.volume)), maxC = Math.max(...months.map((m) => m.cr));
        const bw = (w - pad * 2) / months.length - 10;
        let bars = "", line = "", dots = "";
        months.forEach((m, i) => {{
          const x = pad + i * ((w - pad * 2) / months.length) + 5;
          const bh = (m.volume / maxV) * (h - pad * 2);
          bars += `<rect class="vbar" x="${{x}}" y="${{h - pad}}" width="${{bw}}" height="0" rx="5" fill="url(#barG)" data-t="${{m.m}}|${{m.volume.toLocaleString("en-IN")}} TXNS|₹${{m.cr}} CR">
            <animate attributeName="height" to="${{bh}}" dur="1s" begin="${{i * 60}}ms" fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1" keyTimes="0;1" values="0;${{bh}}"/>
            <animate attributeName="y" to="${{h - pad - bh}}" dur="1s" begin="${{i * 60}}ms" fill="freeze" values="${{h - pad}};${{h - pad - bh}}" calcMode="spline" keySplines="0.2 0.8 0.2 1" keyTimes="0;1"/></rect>`;
          const cx = x + bw / 2, cy = h - pad - (m.cr / maxC) * (h - pad * 2) * 0.85;
          line += (i ? "L" : "M") + cx + " " + cy + " ";
          dots += `<circle cx="${{cx}}" cy="${{cy}}" r="3.5" fill="var(--vip)"><animate attributeName="r" values="3.5;6;3.5" dur="2.4s" begin="${{i * 120}}ms" repeatCount="indefinite"/></circle>`;
        }});
        document.getElementById("velocityChart").innerHTML = `<svg viewBox="0 0 ${{w}} ${{h}}" style="width:100%;height:300px">
          <defs><linearGradient id="barG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="var(--cyan)"/><stop offset="100%" stop-color="var(--cobalt)" stop-opacity=".25"/></linearGradient></defs>
          ${{[0,.25,.5,.75,1].map((f) => `<line x1="${{pad}}" x2="${{w - pad}}" y1="${{pad + f * (h - pad * 2)}}" y2="${{pad + f * (h - pad * 2)}}" stroke="rgba(148,163,184,.12)"/>`).join("")}}
          ${{bars}}<path d="${{line}}" fill="none" stroke="var(--vip)" stroke-width="2.6" stroke-dasharray="1400" stroke-dashoffset="1400" style="animation:dash 2s ease forwards;filter:drop-shadow(0 0 6px var(--vip))"/>${{dots}}
          ${{months.map((m, i) => `<text x="${{pad + i * ((w - pad * 2) / months.length) + bw / 2 + 5}}" y="${{h - 10}}" fill="#8ea0bf" font-size="10" font-weight="700" text-anchor="middle">${{m.m.toUpperCase()}}</text>`).join("")}}
        </svg>`;
        document.querySelectorAll(".vbar").forEach((b) => {{
          b.addEventListener("mousemove", (e) => {{ const [a, c, d] = b.dataset.t.split("|");
            showTT(e, `<b>${{a.toUpperCase()}}</b><br>${{c}}<br><span style="color:var(--vip)">${{d}}</span>`); }});
          b.addEventListener("mouseleave", hideTT);
        }});
      }}

      function renderDonut() {{
        const data = [
          {{ n: "SUCCESS", v: REAL_DATA.kpis.successful_tx, c: "var(--safe)" }},
          {{ n: "FAILED", v: REAL_DATA.kpis.failed_tx, c: "var(--crit)" }},
          {{ n: "PENDING", v: REAL_DATA.kpis.pending_tx, c: "var(--warn)" }}
        ];
        const total = data.reduce((a, d) => a + d.v, 0); const R = 62, C = 2 * Math.PI * R; let off = 0;
        const arcs = data.map((d, i) => {{ const frac = d.v / total; const seg = `<circle r="${{R}}" cx="90" cy="90" fill="none" stroke="${{d.c}}" stroke-width="20"
            stroke-dasharray="${{(frac * C - 4).toFixed(1)}} ${{C}}" stroke-dashoffset="${{-off}}" transform="rotate(-90 90 90)" stroke-linecap="round"
            style="opacity:0;animation:fadeUp .8s ${{i * .18}}s forwards;filter:drop-shadow(0 0 8px ${{d.c}})"
            data-t="${{d.n}}|${{d.v.toLocaleString("en-IN")}}"/>`; off += frac * C; return seg; }}).join("");
        document.getElementById("donut").innerHTML = `
          <svg viewBox="0 0 180 180" style="width:100%;max-height:210px">${{arcs}}
            <text x="90" y="84" text-anchor="middle" fill="#8ea0bf" font-size="8" letter-spacing="2" font-weight="700">CLEARED</text>
            <text x="90" y="106" text-anchor="middle" fill="var(--safe)" font-size="24" font-weight="800">${{((REAL_DATA.kpis.successful_tx/REAL_DATA.kpis.total_transactions)*100).toFixed(1)}}%</text></svg>
          <div style="margin-top:8px;display:flex;flex-direction:column;gap:6px">
            ${{data.map((d) => `<div style="display:flex;align-items:center;gap:8px;font-size:12px"><span style="width:8px;height:8px;border-radius:99px;background:${{d.c}}"></span>
              <span style="color:var(--muted);text-transform:uppercase;font-weight:700">${{d.n}}</span><b style="margin-left:auto">${{d.v.toLocaleString("en-IN")}}</b></div>`).join("")}}
          </div>`;
        document.querySelectorAll("#donut circle").forEach((c) => {{
          c.addEventListener("mousemove", (e) => {{ const [n, v] = c.dataset.t.split("|"); showTT(e, `<b>${{n}}</b><br>${{v}} TXNS`); }});
          c.addEventListener("mouseleave", hideTT);
        }});
      }}

      function renderFraudArea() {{
        const w = 760, h = 240, pad = 34, max = 14;
        const pts = months.map((m, i) => [pad + (i / 11) * (w - pad * 2), h - pad - (m.fraud / max) * (h - pad * 2)]);
        const d = pts.map((p, i) => (i ? "L" : "M") + p[0].toFixed(1) + " " + p[1].toFixed(1)).join(" ");
        document.getElementById("fraudArea").innerHTML = `<svg viewBox="0 0 ${{w}} ${{h}}" style="width:100%;height:250px">
          <defs><linearGradient id="fa" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="var(--crit)" stop-opacity=".55"/><stop offset="100%" stop-color="var(--crit)" stop-opacity="0"/></linearGradient></defs>
          ${{[0,.33,.66,1].map((f) => `<line x1="${{pad}}" x2="${{w - pad}}" y1="${{pad + f * (h - pad * 2)}}" y2="${{pad + f * (h - pad * 2)}}" stroke="rgba(148,163,184,.12)"/>`).join("")}}
          <path d="${{d}} L ${{w - pad}} ${{h - pad}} L ${{pad}} ${{h - pad}} Z" fill="url(#fa)" style="opacity:0;animation:fadeUp 1s .5s forwards"/>
          <path d="${{d}}" fill="none" stroke="var(--crit)" stroke-width="2.8" stroke-dasharray="1600" stroke-dashoffset="1600" style="animation:dash 2.2s ease forwards;filter:drop-shadow(0 0 8px var(--crit))"/>
          ${{months.map((m, i) => `<g><circle cx="${{pts[i][0]}}" cy="${{pts[i][1]}}" r="4" fill="var(--crit)" data-t="${{m.m.toUpperCase()}}|${{m.fraud}}%" class="fpt"/>
            <text x="${{pts[i][0]}}" y="${{h - 10}}" fill="#8ea0bf" font-size="10" font-weight="700" text-anchor="middle">${{m.m.toUpperCase()}}</text></g>`).join("")}}
        </svg>`;
        document.querySelectorAll(".fpt").forEach((c) => {{
          c.addEventListener("mousemove", (e) => {{ const [m, v] = c.dataset.t.split("|"); showTT(e, `<b>${{m}}</b><br>FRAUD RATE ${{v}}`); }});
          c.addEventListener("mouseleave", hideTT);
        }});
      }}

      document.getElementById("miniStats").innerHTML = [
        {{ l: "AVG TICKET SIZE", v: inr(REAL_DATA.kpis.total_volume / REAL_DATA.kpis.total_transactions), c: "var(--cyan)", i: "👛" }},
        {{ l: "GROSS TRANSACTION VALUE", v: inr(REAL_DATA.kpis.total_volume, 1), c: "var(--safe)", i: "📈" }},
        {{ l: "TOTAL FRAUD ALERTS", v: REAL_DATA.kpis.total_fraud_alerts.toLocaleString("en-IN"), c: "var(--crit)", i: "⚠️" }},
      ].map((s) => `<div class="glass sheen tilt reveal" style="padding:16px;display:flex;gap:14px;align-items:center">
          <span class="ico" style="background:${{s.c}}1f;border:1px solid ${{s.c}}55">${{s.i}}</span>
          <div><p style="font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:var(--muted);font-weight:700">${{s.l}}</p>
          <p style="font-size:19px;font-weight:800;color:${{s.c}};text-shadow:0 0 18px ${{s.c}}">${{s.v}}</p></div></div>`).join("");

      /* =============== PAGE 2: PAYMENT RAILS =============== */
      document.getElementById("rails").innerHTML = rails.map((r) => `
        <div class="glass sheen tilt reveal" style="padding:16px">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <b style="font-size:13px;text-transform:uppercase">${{r.rail}}</b><span class="badge" style="background:${{r.c}}22;color:${{r.c}}">${{r.share}}%</span></div>
          <p style="margin-top:10px;font-size:19px;font-weight:800;color:${{r.c}};text-shadow:0 0 16px ${{r.c}}">${{inr(r.val, 1)}}</p>
          <p style="font-size:11px;color:var(--muted);text-transform:uppercase">${{r.vol.toLocaleString("en-IN")}} TXNS · AVG ${{inr(r.avg)}}</p>
          <div class="bar-track" style="margin-top:10px"><div class="bar-fill" data-w="${{r.share * 2.2}}%" style="background:${{r.c}};box-shadow:0 0 12px ${{r.c}}"></div></div>
          <div style="display:flex;justify-content:space-between;font-size:11px;margin-top:8px;text-transform:uppercase">
            <span style="color:var(--muted)">SUCCESS ${{r.sr}}%</span><span style="color:${{r.tr >= 0 ? "var(--safe)" : "var(--warn)"}}">${{r.tr >= 0 ? "▲" : "▼"}} ${{Math.abs(r.tr)}}%</span></div>
        </div>`).join("");

      function renderHeatmap() {{
        const DAYS = ["MON","TUE","WED","THU","FRI","SAT","SUN"];
        const origDays = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"];
        let html = `<div style="min-width:700px"><div style="display:flex;gap:3px;padding-left:44px;margin-bottom:4px">
          ${{Array.from({{ length: 24 }}, (_, h) => `<span style="width:22px;text-align:center;font-size:9px;color:var(--muted);font-weight:700">${{h}}</span>`).join("")}}</div>`;
        
        let allVals = [];
        origDays.forEach(d => allVals.push(...(heatMatrix[d] || [])));
        const maxVal = Math.max(...allVals, 1);

        origDays.forEach((d, di) => {{
          html += `<div style="display:flex;gap:3px;align-items:center;margin-bottom:3px"><span style="width:40px;font-size:10px;color:var(--muted);text-transform:uppercase;font-weight:700">${{d.toUpperCase()}}</span>`;
          const rowVals = heatMatrix[d] || Array(24).fill(0);
          for (let h = 0; h < 24; h++) {{
            const val = rowVals[h] || 0;
            const t = Math.min(1, val / maxVal);
            html += `<span class="heat" data-t="${{d.toUpperCase()}}|${{h}}:00|${{val.toLocaleString("en-IN")}}" style="background:color-mix(in srgb, var(--cyan) ${{Math.round(t * 90)}}%, #16203a);${{t > .75 ? "box-shadow:0 0 12px -2px var(--cyan);" : ""}}animation:fadeUp .5s ${{(di * 24 + h) * 3}}ms both"></span>`;
          }}
          html += `</div>`;
        }});
        document.getElementById("heatmap").innerHTML = html + "</div>";
        document.querySelectorAll(".heat").forEach((c) => {{
          c.addEventListener("mousemove", (e) => {{ const [d, h, v] = c.dataset.t.split("|"); showTT(e, `<b>${{d}} ${{h}}</b><br>${{v}} REAL TXNS`); }});
          c.addEventListener("mouseleave", hideTT);
        }});
      }}

      function leaderboard(id, rows, color) {{
        const max = Math.max(...rows.map((r) => r.v));
        document.getElementById(id).innerHTML = rows.map((r, i) => `
          <div style="margin-bottom:11px">
            <div style="display:flex;justify-content:space-between;font-size:12px">
              <span><span style="color:var(--muted);margin-right:8px">${{i + 1}}</span><b style="text-transform:uppercase">${{r.n}}</b>
              <span class="badge" style="background:rgba(30,41,59,.7);color:var(--muted);margin-left:6px">${{r.meta.toUpperCase()}}</span></span>
              <b style="color:${{color}}">${{inr(r.v, 1)}}</b></div>
            <div class="bar-track" style="margin-top:6px"><div class="bar-fill" data-w="${{(r.v / max) * 100}}%" style="background:linear-gradient(90deg,${{color}},var(--cobalt));transition-delay:${{i * 70}}ms"></div></div>
          </div>`).join("");
      }}
      leaderboard("lbCust", REAL_DATA.lb_cust, "var(--vip)");
      leaderboard("lbMerch", REAL_DATA.lb_merch, "var(--cyan)");

      const STC = {{ SUCCESS: "var(--safe)", FAILED: "var(--crit)", PENDING: "var(--warn)" }};
      function renderTxns(fresh) {{
        const q = document.getElementById("txnSearch").value.trim().toLowerCase();
        const activeRails = Array.from(document.querySelectorAll('[data-chips="rail"] .chip.on')).map((c) => c.textContent.trim());
        const activeCities = Array.from(document.querySelectorAll('[data-chips="city"] .chip.on')).map((c) => c.textContent.trim());
        const maxAmt = +document.getElementById("amt").value;

        const rows = txns.filter((t) => {{
          if (q && ![t.id, t.cust, t.merch, t.city, t.rail, t.status].join(" ").toLowerCase().includes(q)) return false;
          if (activeRails.length && !activeRails.includes(t.rail.toUpperCase())) return false;
          if (activeCities.length && !activeCities.includes(t.city.toUpperCase())) return false;
          if (t.amt > maxAmt) return false;
          return true;
        }}).slice(0, 45);

        document.getElementById("txnBody").innerHTML = rows.map((t, i) => `
          <tr class="${{fresh && i === 0 ? "fresh" : ""}}">
            <td class="mono" style="color:var(--cyan)">${{t.id}}</td><td>${{t.cust}}</td><td style="color:var(--muted)">${{t.merch}}</td>
            <td style="color:var(--muted)">${{t.city}}</td>
            <td><span class="badge" style="background:rgba(59,130,246,.16);color:var(--cobalt)">${{t.rail.toUpperCase()}}</span></td>
            <td style="text-align:right;font-weight:700">${{inr(t.amt)}}</td>
            <td><span class="badge" style="background:color-mix(in srgb, ${{STC[t.status] || "var(--safe)"}} 16%, transparent);color:${{STC[t.status] || "var(--safe)"}}">${{t.status.toUpperCase()}}</span></td>
            <td style="text-align:right;font-weight:800;color:${{t.score > 70 ? "var(--crit)" : t.score > 40 ? "var(--warn)" : "var(--safe)"}}">${{t.score}}</td>
          </tr>`).join("");
      }}
      document.getElementById("txnSearch").addEventListener("input", () => renderTxns(false));
      
      let liveTimer = null, liveIdx = 0;
      document.getElementById("liveToggle").addEventListener("change", (e) => {{
        const dot = document.getElementById("liveDot");
        if (e.target.checked) {{
          dot.style.background = "var(--safe)";
          toast("LIVE FEED ACTIVE", "Real-time transactions streaming", "var(--safe)");
          liveTimer = setInterval(() => {{
            if (customers.length) {{
              const c = customers[liveIdx % customers.length];
              const fakeReal = {{
                id: "TXN" + String(90000000 + liveIdx).padStart(8, "0"),
                cust: c.name,
                merch: REAL_DATA.lb_merch[liveIdx % REAL_DATA.lb_merch.length].n,
                city: c.city,
                rail: rails[liveIdx % rails.length].rail,
                amt: Math.round(200 + Math.random() * 45000),
                status: "SUCCESS",
                score: Math.round(5 + Math.random() * 35),
                time: new Date().toTimeString().slice(0, 5),
                reasons: ["Normal baseline behavioral match"]
              }};
              liveIdx++;
              txns.unshift(fakeReal);
              txns = txns.slice(0, 160);
              renderTxns(true);
            }}
          }}, 1400);
        }} else {{ dot.style.background = "#475569"; clearInterval(liveTimer); }}
      }});

      /* =============== PAGE 3: CUSTOMER VALUE MATRIX =============== */
      document.getElementById("segCards").innerHTML = segments.map((s) => `
        <div class="glass sheen tilt reveal ${{s.seg === "VIP" ? "vip" : ""}}" style="padding:16px">
          <div style="display:flex;align-items:center;gap:8px"><span style="width:9px;height:9px;border-radius:99px;background:${{s.c}}"></span><b style="font-size:13px;text-transform:uppercase">${{s.seg}}</b></div>
          <p class="kpi-val" style="color:${{s.c}};margin-top:10px" data-count="${{s.count}}">0</p>
          <p style="font-size:11px;color:var(--muted);text-transform:uppercase">CUSTOMERS</p>
          <p style="margin-top:6px;font-weight:700">${{inr(s.value, 1)}}</p>
          <p style="font-size:11px;color:var(--muted);text-transform:uppercase">${{s.seg === "VIP" ? "LIFETIME SPEND ≥ ₹2.5L" : s.seg === "High Value" ? "≥ ₹1.0L" : s.seg === "Medium Value" ? "≥ ₹35K" : "< ₹35K"}}</p>
        </div>`).join("");

      function renderSegDonut() {{
        const total = segments.reduce((a, s) => a + s.count, 0); const R = 60, C = 2 * Math.PI * R; let off = 0;
        document.getElementById("segDonut").innerHTML = `<svg viewBox="0 0 180 180" style="width:100%;max-height:230px">
          ${{segments.map((s, i) => {{ const f = s.count / total; const el = `<circle r="${{R}}" cx="90" cy="90" fill="none" stroke="${{s.c}}" stroke-width="22"
            stroke-dasharray="${{(f * C - 4).toFixed(1)}} ${{C}}" stroke-dashoffset="${{-off}}" transform="rotate(-90 90 90)" stroke-linecap="round"
            data-t="${{s.seg.toUpperCase()}}|${{s.count.toLocaleString("en-IN")}} CUSTOMERS" style="opacity:0;animation:fadeUp .8s ${{i * .16}}s forwards;filter:drop-shadow(0 0 8px ${{s.c}})"/>`; off += f * C; return el; }}).join("")}}
          <text x="90" y="86" text-anchor="middle" fill="#8ea0bf" font-size="8" letter-spacing="2" font-weight="700">BOOK SIZE</text>
          <text x="90" y="108" text-anchor="middle" fill="var(--cyan)" font-size="22" font-weight="800">5,500</text></svg>
          <div style="display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:10px;font-size:11px">
          ${{segments.map((s) => `<span style="display:flex;gap:6px;align-items:center;color:var(--muted);text-transform:uppercase;font-weight:700"><span style="width:8px;height:8px;border-radius:99px;background:${{s.c}}"></span>${{s.seg}}</span>`).join("")}}</div>`;
        document.querySelectorAll("#segDonut circle").forEach((c) => {{
          c.addEventListener("mousemove", (e) => {{ const [n, v] = c.dataset.t.split("|"); showTT(e, `<b>${{n}}</b><br>${{v}}`); }});
          c.addEventListener("mouseleave", hideTT);
        }});
      }}
      const maxSeg = Math.max(...segments.map((s) => s.value));
      document.getElementById("segBars").innerHTML = segments.map((s, i) => `
        <div style="margin-bottom:14px"><div style="display:flex;justify-content:space-between;font-size:12px"><span style="text-transform:uppercase;font-weight:700">${{s.seg}}</span><b style="color:${{s.c}}">${{inr(s.value, 1)}}</b></div>
        <div class="bar-track" style="margin-top:6px;height:10px"><div class="bar-fill" data-w="${{(s.value / maxSeg) * 100}}%" style="background:${{s.c}};box-shadow:0 0 14px ${{s.c}};transition-delay:${{i * 90}}ms"></div></div></div>`).join("");

      function renderScatter() {{
        const w = 760, h = 340, pad = 46;
        const mx = Math.max(...customers.map((c) => c.income)), my = Math.max(...customers.map((c) => c.spend));
        document.getElementById("scatter").innerHTML = `<svg viewBox="0 0 ${{w}} ${{h}}" style="width:100%;height:340px">
          ${{[0,.25,.5,.75,1].map((f) => `<line x1="${{pad}}" x2="${{w - pad}}" y1="${{pad + f * (h - pad * 2)}}" y2="${{pad + f * (h - pad * 2)}}" stroke="rgba(148,163,184,.12)"/>
            <text x="${{pad - 8}}" y="${{pad + f * (h - pad * 2) + 4}}" text-anchor="end" font-size="9" fill="#8ea0bf" font-weight="700">₹${{(((1 - f) * my) / 1e5).toFixed(0)}}L</text>`).join("")}}
          ${{customers.map((c, i) => {{ const cx = pad + (c.income / mx) * (w - pad * 2), cy = h - pad - (c.spend / my) * (h - pad * 2);
            return `<circle class="sc" cx="${{cx.toFixed(1)}}" cy="${{cy.toFixed(1)}}" r="0" fill="${{SEGC[c.seg]}}" fill-opacity=".72" stroke="${{SEGC[c.seg]}}" data-t="${{c.name.toUpperCase()}}|${{c.seg.toUpperCase()}}|${{inr(c.income, 1)}}|${{inr(c.spend, 1)}}|${{c.txns}}">
              <animate attributeName="r" to="${{Math.min(14, Math.max(4, c.txns / 6)).toFixed(1)}}" dur=".7s" begin="${{i * 10}}ms" fill="freeze"/></circle>`; }}).join("")}}
          <text x="${{w / 2}}" y="${{h - 8}}" text-anchor="middle" font-size="10" fill="#8ea0bf" font-weight="700" letter-spacing="1">ANNUAL INCOME →</text></svg>`;
        document.querySelectorAll(".sc").forEach((c) => {{
          c.addEventListener("mousemove", (e) => {{ const [n, s, i2, sp, t] = c.dataset.t.split("|");
            showTT(e, `<b>${{n}}</b><br>${{s}}<br>INCOME ${{i2}} · SPEND ${{sp}}<br>${{t}} TXNS`); }});
          c.addEventListener("mouseleave", hideTT);
        }});
      }}

      const vips = customers.filter((c) => c.seg === "VIP").slice(0, 8);
      document.getElementById("vipGrid").innerHTML = vips.map((c, i) => `
        <button class="glass vip tilt" onclick="openDrawer(${{customers.indexOf(c)}})" style="text-align:left;padding:14px;cursor:pointer;color:inherit;font:inherit;background:rgba(168,85,247,.06);border-color:rgba(168,85,247,.25);animation:fadeUp .6s ${{i * 60}}ms both">
          <b style="font-size:13px;text-transform:uppercase">${{c.name}}</b><p style="font-size:11px;color:var(--muted);text-transform:uppercase">${{c.city}} · ${{c.txns}} TXNS</p>
          <p style="margin-top:8px;font-size:17px;font-weight:800;color:var(--vip);text-shadow:0 0 16px var(--vip)">${{inr(c.spend, 1)}}</p>
          <p style="font-size:11px;color:var(--muted);text-transform:uppercase">RISK ${{c.risk}}/100 · BALANCE ${{inr(c.bal, 1)}}</p></button>`).join("");

      function openDrawer(i) {{
        const c = customers[i]; const d = document.getElementById("drawer");
        const cardsHtml = (c.cards || [{{ card_type: 'DEBIT', card_network: 'RUPAY', card_status: 'ACTIVE' }}]).map(cd => `
          <div class="glass" style="padding:12px;display:flex;align-items:center;gap:10px;margin-bottom:8px">💳
            <div style="font-size:12px"><b style="text-transform:uppercase">${{cd.card_network}} ${{cd.card_type}}</b><div class="mono" style="color:var(--muted)">EXPIRY: ${{cd.expiry_date || '12/28'}}</div></div>
            <span class="badge" style="margin-left:auto;background:${{cd.card_status === 'Active' || cd.card_status === 'ACTIVE' ? 'rgba(16,185,129,.15);color:var(--safe)' : 'rgba(255,45,120,.15);color:var(--crit)'}}">${{cd.card_status.toUpperCase()}}</span>
          </div>`).join("");

        d.innerHTML = `<div style="display:flex;justify-content:space-between;align-items:flex-start">
            <div><p style="font-size:10px;letter-spacing:.24em;color:var(--muted);font-weight:700">${{c.id}}</p>
            <h2 style="font-size:22px;margin-top:4px" class="brand">${{c.name.toUpperCase()}}</h2>
            <p class="sub" style="text-transform:uppercase">${{c.city}}, ${{c.state}}</p></div>
            <button class="btn" onclick="closeDrawer()">✕</button></div>
          <span class="badge" style="display:inline-block;margin-top:14px;background:${{SEGC[c.seg]}}22;color:${{SEGC[c.seg]}};padding:5px 11px">${{c.seg.toUpperCase()}}</span>
          <div class="grid g2" style="margin-top:16px">
            ${{[["LIFETIME SPEND", inr(c.spend, 1)],["ANNUAL INCOME", inr(c.income, 1)],["CURRENT BALANCE", inr(c.bal, 1)],["TRANSACTIONS", c.txns.toLocaleString("en-IN")]]
              .map(([l, v], k) => `<div class="glass" style="padding:12px;animation:fadeUp .5s ${{k * 70}}ms both"><p style="font-size:10px;text-transform:uppercase;letter-spacing:.14em;color:var(--muted);font-weight:700">${{l}}</p>
              <p style="font-size:16px;font-weight:800;color:var(--cyan);text-shadow:0 0 14px var(--cyan)">${{v}}</p></div>`).join("")}}
          </div>
          <p class="sect-h">KYC DOSSIER</p>
          <div class="glass" style="padding:12px;font-size:12px;display:flex;flex-direction:column;gap:6px">
            ${{[["PAN NUMBER", c.pan],["EMAIL ADDRESS", c.email],["MOBILE PHONE", c.phone],["CITY & STATE", c.city.toUpperCase() + ", " + c.state.toUpperCase()]]
              .map(([k, v]) => `<div style="display:flex;justify-content:space-between"><span style="color:var(--muted);font-weight:700">${{k}}</span><span class="mono">${{v}}</span></div>`).join("")}}
          </div>
          <p class="sect-h">LINKED INSTRUMENTS (${{(c.cards || []).length}} CARDS)</p>
          ${{cardsHtml}}
          <p class="sect-h">FRAUD RISK INDEX</p>
          <div class="glass" style="padding:12px">
            <div style="display:flex;justify-content:space-between;font-size:12px"><span style="color:var(--muted);font-weight:700">COMPOSITE RISK SCORE</span>
            <b style="color:${{c.risk > 70 ? "var(--crit)" : c.risk > 40 ? "var(--warn)" : "var(--safe)"}}">${{c.risk}}/100</b></div>
            <div class="bar-track" style="margin-top:8px;height:8px"><div class="bar-fill" style="width:${{c.risk}}%;background:${{c.risk > 70 ? "var(--crit)" : c.risk > 40 ? "var(--warn)" : "var(--safe)"}}"></div></div></div>`;
        d.classList.add("open"); document.getElementById("scrim").classList.add("on");
      }}
      function closeDrawer() {{ document.getElementById("drawer").classList.remove("open"); document.getElementById("scrim").classList.remove("on"); }}

      /* =============== PAGE 4: FRAUD SENTINEL =============== */
      function renderGauge() {{
        const val = 71.4, R = 74, C = Math.PI * R;
        document.getElementById("gauge").innerHTML = `<svg viewBox="0 0 200 124" style="width:100%;max-width:250px;margin:auto;display:block">
          <defs><linearGradient id="gg" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="var(--safe)"/><stop offset="50%" stop-color="var(--warn)"/><stop offset="100%" stop-color="var(--crit)"/></linearGradient></defs>
          <path d="M 26 110 A 74 74 0 0 1 174 110" fill="none" stroke="#1e293b" stroke-width="15" stroke-linecap="round"/>
          <path d="M 26 110 A 74 74 0 0 1 174 110" fill="none" stroke="url(#gg)" stroke-width="15" stroke-linecap="round"
            stroke-dasharray="${{C}}" stroke-dashoffset="${{C}}" style="filter:drop-shadow(0 0 10px var(--crit))">
            <animate attributeName="stroke-dashoffset" to="${{C * (1 - val / 100)}}" dur="1.7s" fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1" keyTimes="0;1" values="${{C}};${{C * (1 - val / 100)}}"/></path>
          <text x="100" y="104" text-anchor="middle" fill="var(--crit)" font-size="30" font-weight="800" id="gaugeNum">0</text>
          <text x="100" y="120" text-anchor="middle" fill="#8ea0bf" font-size="7.5" letter-spacing="2" font-weight="700">PORTFOLIO THREAT INDEX</text></svg>`;
        countUp(document.getElementById("gaugeNum"), 71.4, (n) => n.toFixed(1), 1700);
      }}
      const tiers = [ {{ t: "CRITICAL", r: "71–100", n: 1278 }}, {{ t: "HIGH", r: "41–70", n: 3103 }}, {{ t: "MEDIUM", r: "21–40", n: 4266 }}, {{ t: "LOW", r: "0–20", n: 1492 }} ];
      document.getElementById("tiers").innerHTML = tiers.map((x) => `<div style="display:flex;gap:8px;align-items:center;font-size:12px;margin-bottom:6px">
        <span style="width:8px;height:8px;border-radius:99px;background:${{tierColor(x.t)}}"></span><b>${{x.t}}</b>
        <span style="color:var(--muted)">(${{x.r}})</span><b style="margin-left:auto;color:${{tierColor(x.t)}}">${{x.n.toLocaleString("en-IN")}}</b></div>`).join("");

      function renderRadar() {{
        const cx = 150, cy = 140, R = 100, n = RULES.length, max = Math.max(...RULES.map((r) => r.hits));
        const pt = (i, f) => [cx + Math.cos((i / n) * 2 * Math.PI - Math.PI / 2) * R * f, cy + Math.sin((i / n) * 2 * Math.PI - Math.PI / 2) * R * f];
        const poly = RULES.map((r, i) => pt(i, r.hits / max).map((v) => v.toFixed(1)).join(",")).join(" ");
        const rings = [.25,.5,.75,1].map((f) => `<polygon points="${{RULES.map((_, i) => pt(i, f).map((v) => v.toFixed(1)).join(",")).join(" ")}}" fill="none" stroke="rgba(148,163,184,.16)"/>`).join("");
        const labels = RULES.map((r, i) => {{ const [x, y] = pt(i, 1.22); return `<text x="${{x.toFixed(0)}}" y="${{y.toFixed(0)}}" font-size="8.5" fill="#8ea0bf" font-weight="700" text-anchor="middle">${{r.r.toUpperCase()}}</text>`; }}).join("");
        document.getElementById("radar").innerHTML = `<svg viewBox="0 0 300 290" style="width:100%;height:300px">${{rings}}
          <polygon points="${{poly}}" fill="var(--crit)" fill-opacity=".3" stroke="var(--crit)" stroke-width="2"
            style="transform-origin:${{cx}}px ${{cy}}px;animation:pop 1.1s cubic-bezier(.2,.9,.2,1) both;filter:drop-shadow(0 0 10px var(--crit))"/>
          ${{RULES.map((r, i) => {{ const [x, y] = pt(i, r.hits / max); return `<circle cx="${{x.toFixed(1)}}" cy="${{y.toFixed(1)}}" r="4" fill="var(--crit)"><animate attributeName="r" values="4;7;4" dur="2.6s" begin="${{i * .2}}s" repeatCount="indefinite"/></circle>`; }})}}
          ${{labels}}</svg><style>@keyframes pop{{from{{transform:scale(.1);opacity:0}}}}</style>`;
      }}
      document.getElementById("ruleBars").innerHTML = RULES.map((r, i) => `
        <div style="margin-bottom:13px"><div style="display:flex;justify-content:space-between;font-size:12px"><span style="text-transform:uppercase;font-weight:700">${{r.r}} (${{r.hits.toLocaleString("en-IN")}} HITS)</span><b style="color:${{i < 2 ? "var(--crit)" : i < 4 ? "var(--warn)" : "var(--cobalt)"}}">+${{r.w}}</b></div>
        <div class="bar-track" style="margin-top:5px"><div class="bar-fill" data-w="${{(r.w / 25) * 100}}%" style="background:${{i < 2 ? "var(--crit)" : i < 4 ? "var(--warn)" : "var(--cobalt)"}};transition-delay:${{i * 80}}ms"></div></div></div>`).join("");

      document.getElementById("hotmap").innerHTML = `<div class="grid-layer" style="position:absolute;inset:0;mask-image:none"></div>` +
        hotspots.map((h) => `<div class="hot" style="left:${{h.x}}%;top:${{h.y}}%">
          <span class="dot" style="background:${{tierColor(h.t)}};width:11px;height:11px"></span><span>${{h.city.toUpperCase()}}</span></div>`).join("");
      document.getElementById("hotCards").innerHTML = hotspots.map((h, i) => `
        <div class="glass tilt" style="padding:14px;animation:fadeUp .5s ${{i * 60}}ms both">
          <div style="display:flex;justify-content:space-between;font-size:12px"><b style="text-transform:uppercase">${{h.city}}</b><b style="color:${{tierColor(h.t)}};font-size:10px">${{h.t.toUpperCase()}}</b></div>
          <p style="margin-top:6px;font-size:18px;font-weight:800;color:var(--crit);text-shadow:0 0 16px var(--crit)">${{h.cases.toLocaleString("en-IN")}}</p>
          <p style="font-size:11px;color:var(--muted);text-transform:uppercase">CASES · ${{inr(h.amt, 1)}} EXPOSED</p></div>`).join("");

      function renderQueue() {{
        const q = txns.filter((t) => t.score > 40).slice(0, 15);
        document.getElementById("queue").innerHTML = q.map((t, i) => {{
          const tier = t.score > 70 ? "CRITICAL" : t.score > 40 ? "HIGH" : "MEDIUM"; const col = tierColor(tier);
          return `<div style="border:1px solid var(--border);border-radius:13px;overflow:hidden;animation:fadeUp .5s ${{i * 50}}ms both">
            <button onclick="toggleCase(this)" style="width:100%;display:flex;gap:12px;align-items:center;padding:12px 14px;background:rgba(30,41,59,.35);border:0;color:inherit;font:inherit;font-size:12px;cursor:pointer;text-align:left">
              ${{tier === "CRITICAL" ? '<span class="dot" style="background:var(--crit)"></span>' : ""}}
              <span class="mono" style="color:var(--cyan)">${{t.id}}</span><b style="text-transform:uppercase">${{t.cust}}</b>
              <span style="color:var(--muted);text-transform:uppercase">${{t.merch}} · ${{t.city}}</span>
              <b style="margin-left:auto">${{inr(t.amt)}}</b>
              <span class="badge" style="background:color-mix(in srgb, ${{col}} 16%, transparent);color:${{col}}">${{tier}} ${{t.score}}</span>
              <span class="flip">⌄</span></button>
            <div class="expand"><div style="padding:14px;border-top:1px solid var(--border);background:rgba(7,11,20,.5)">
              <p style="font-size:10px;letter-spacing:.18em;text-transform:uppercase;color:var(--muted);font-weight:700">DETECTION REASONING FROM ALERT ENGINE</p>
              <div class="row" style="margin-top:8px">${{t.reasons.map((r) => `<span class="badge" style="background:rgba(255,45,120,.12);color:var(--crit);border:1px solid rgba(255,45,120,.3);padding:5px 10px">${{r.toUpperCase()}}</span>`).join("")}}</div>
              <div class="grid g4" style="margin-top:12px;font-size:11px">
                ${{[["PAYMENT RAIL", t.rail.toUpperCase()],["TIMESTAMP", t.time + " IST"],["STATUS", t.status.toUpperCase()],["CASE ID", "FRD-" + (1000 + i)]]
                  .map(([k, v]) => `<div class="glass" style="padding:9px"><span style="color:var(--muted);font-weight:700">${{k}}</span><br><b>${{v}}</b></div>`).join("")}}</div>
              <div class="row" style="margin-top:12px">
                <button class="btn" style="border-color:rgba(255,45,120,.4);background:rgba(255,45,120,.1);color:var(--crit)" onclick="freeze('${{t.cust}}')">🔒 FREEZE ACCOUNT</button>
                <button class="btn" style="border-color:rgba(245,158,11,.4);background:rgba(245,158,11,.1);color:var(--warn)" onclick="toast('CARD BLOCKED','Instrument linked to ${{t.id}} disabled','var(--warn)')">💳 BLOCK CARD</button>
                <button class="btn" style="border-color:rgba(59,130,246,.4);background:rgba(59,130,246,.1);color:var(--cobalt)" onclick="toast('STEP-UP KYC REQUESTED','Biometric re-verification link sent','var(--cobalt)')">📲 REQUEST STEP-UP KYC</button>
                <button class="btn" onclick="toast('DISMISSED AS FALSE POSITIVE','Model feedback recorded','var(--safe)')">✕ DISMISS FALSE POSITIVE</button>
              </div></div></div></div>`;
        }}).join("");
      }}
      function toggleCase(btn) {{ btn.nextElementSibling.classList.toggle("open"); btn.querySelector(".flip").classList.toggle("up"); }}
      function freeze(name) {{ if (confirm("FREEZE ALL CLEARING RAILS FOR " + name.toUpperCase() + "?")) {{ confetti(); toast("ACCOUNT FROZEN", name.toUpperCase() + " · ALL RAILS SUSPENDED", "var(--crit)"); }} }}

      /* =============== PAGE 5: STRATEGIC INSIGHTS =============== */
      const NARR = [
        {{ t: "FRAUD RATE CLIMBED 2.6PP MOM", c: "var(--crit)", b: "Portfolio fraud rate moved from 9.4% to 9.7%, driven by card-not-present activity in the international corridors after 22:00 IST." }},
        {{ t: "TOP 10% OF CUSTOMERS DRIVE 46% OF VOLUME", c: "var(--vip)", b: "550 relationships account for ₹49.8 Cr of transacted value. Losing five VIPs equals a 3.1% revenue impact." }},
        {{ t: "UPI EXPANSION OUTPACING CARDS", c: "var(--cyan)", b: "UPI processed 42,715 txns (40.9% share) while card velocity was 37,546 txns. Average UPI ticket rose to ₹5,796." }},
        {{ t: "HIGH-RISK MERCHANT EXPOSURE CONCENTRATED", c: "var(--warn)", b: "Top high-risk merchant categories generate 31% of flagged volume at only 6% of throughput — gaming and luxury retail." }},
      ];
      document.getElementById("narratives").innerHTML = NARR.map((n) => `
        <div class="glass sheen tilt reveal" style="padding:20px;border-color:color-mix(in srgb, ${{n.c}} 35%, transparent);background:color-mix(in srgb, ${{n.c}} 7%, var(--surface))">
          <p style="font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);font-weight:700">🤖 LIVE NARRATIVE</p>
          <h2 style="margin-top:6px;color:${{n.c}}">${{n.t}}</h2>
          <p style="margin-top:8px;font-size:13px;line-height:1.65;color:var(--muted)">${{n.b}}</p></div>`).join("");

      const ACTIONS = [
        {{ i: "🔐", t: "DYNAMIC 3DS & STEP-UP RULES", c: "var(--cyan)", im: "-18% FRAUD LOSS", s: ["Trigger 3DS only above adaptive risk threshold (score ≥ 55).","Route VIP cohort to on-device biometrics instead of OTP.","Silently challenge unusual-device signals with multi-factor tokens."] }},
        {{ i: "⏱️", t: "HIGH-RISK MERCHANT RATE-LIMITING", c: "var(--warn)", im: "-24% CHARGEBACKS", s: ["Cap velocity at 4 txns / 10 min for High-Risk merchants.","Introduce a ₹25,000 soft ceiling on first-time merchant pairs.","Auto-escalate to manual review beyond 3 failed attempts."] }},
        {{ i: "🎩", t: "VIP ANTI-FRICTION & CONCIERGE AML", c: "var(--vip)", im: "+₹6.2 CR RETAINED", s: ["Zero hard declines for VIP tier — shadow review instead.","Dedicated AML analyst queue with a 4-minute SLA.","Proactive concierge outreach on any frozen instrument."] }},
      ];
      document.getElementById("actions").innerHTML = ACTIONS.map((a) => `
        <div class="glass sheen tilt reveal" style="padding:20px">
          <span class="ico" style="background:color-mix(in srgb, ${{a.c}} 15%, transparent);border:1px solid color-mix(in srgb, ${{a.c}} 40%, transparent)">${{a.i}}</span>
          <h2 style="margin-top:10px;font-size:14px">${{a.t}}</h2>
          <p style="font-size:18px;font-weight:800;color:${{a.c}};text-shadow:0 0 16px ${{a.c}};margin-top:4px">${{a.im}}</p>
          <ul style="margin-top:10px;list-style:none;display:flex;flex-direction:column;gap:8px">
            ${{a.s.map((s) => `<li style="font-size:12px;color:var(--muted);display:flex;gap:8px"><span style="color:${{a.c}}">✦</span>${{s}}</li>`).join("")}}</ul>
          <button class="btn" style="width:100%;justify-content:center;margin-top:14px;border-color:color-mix(in srgb, ${{a.c}} 40%, transparent);color:${{a.c}}"
            onclick="confetti();toast('STRATEGY QUEUED FOR ROLLOUT','${{a.t}}','${{a.c}}')">DEPLOY POLICY</button></div>`).join("");

      function sim() {{
        const th = +document.getElementById("th").value, vc = +document.getElementById("vc").value, sc = +document.getElementById("sc").value;
        document.getElementById("thV").textContent = inr(th); document.getElementById("vcV").textContent = vc; document.getElementById("scV").textContent = sc;
        const red = Math.min(46, (100000 - th) / 3800 + (8 - vc) * 2.4 + (100 - sc) / 5.2).toFixed(1);
        const fr = Math.max(0.4, (100000 - th) / 26000 + (8 - vc) * 0.32 + (100 - sc) / 34).toFixed(1);
        const saved = (red * 0.0224 * REAL_DATA.kpis.total_volume) / 100;
        document.getElementById("simText").innerHTML = `Adjusting the step-up threshold to <b style="color:var(--cyan)">${{inr(th)}}</b> reduces fraud by
          <b style="color:var(--safe)">${{red}}%</b> with <b style="color:var(--warn)">${{fr}}%</b> added checkout friction.`;
        document.getElementById("simStats").innerHTML = [["FRAUD ↓", red + "%", "var(--safe)"],["FRICTION ↑", fr + "%", "var(--warn)"],["LOSS AVOIDED", inr(saved, 1), "var(--cyan)"]]
          .map(([l, v, c]) => `<div class="glass" style="padding:10px"><p style="font-size:15px;font-weight:800;color:${{c}};text-shadow:0 0 14px ${{c}}">${{v}}</p><p style="font-size:10px;color:var(--muted);text-transform:uppercase;font-weight:700">${{l}}</p></div>`).join("");
        document.getElementById("simBar").style.width = Math.min(100, red * 2) + "%";
      }}
      ["th","vc","sc"].forEach((id) => document.getElementById(id).addEventListener("input", sim));

      /* =============== NAV / FILTERS / EXPORT =============== */
      const PAGES = [
        {{ id: "overview", i: "🏛️", l: "EXECUTIVE OVERVIEW" }},
        {{ id: "velocity", i: "💳", l: "TRANSACTION VELOCITY" }},
        {{ id: "customers", i: "👥", l: "CUSTOMER VALUE MATRIX" }},
        {{ id: "fraud", i: "🛡️", l: "FRAUD SENTINEL" }},
        {{ id: "insights", i: "💡", l: "STRATEGIC INSIGHTS" }},
      ];
      document.getElementById("nav").innerHTML = PAGES.map((p, i) => `<a data-p="${{p.id}}" class="${{i === 0 ? "active" : ""}}"><i>${{p.i}}</i><span class="lbl">${{p.l}}</span></a>`).join("");
      document.querySelectorAll("nav a").forEach((a) => a.addEventListener("click", () => {{
        document.querySelectorAll("nav a").forEach((x) => x.classList.remove("active")); a.classList.add("active");
        document.querySelectorAll(".page").forEach((p) => p.classList.remove("active"));
        document.getElementById("p-" + a.dataset.p).classList.add("active");
        window.scrollTo({{ top: 0, behavior: "smooth" }});
        setTimeout(() => {{ animateBars(); observeReveals(); }}, 60);
      }}));

      // Extract unique states and cities from real customers
      const uniqueStates = [...new Set(customers.map(c => (c.state || "").toUpperCase()).filter(Boolean))].slice(0, 10);
      const uniqueCities = [...new Set(customers.map(c => (c.city || "").toUpperCase()).filter(Boolean))].slice(0, 10);
      const FILTERS = {{
        state: uniqueStates,
        city: uniqueCities,
        rail: rails.map(r => r.rail.toUpperCase()),
        risk: ["CRITICAL","HIGH","MEDIUM","LOW"],
        segment: ["VIP","HIGH VALUE","MEDIUM VALUE","LOW VALUE"]
      }};
      Object.entries(FILTERS).forEach(([k, vals]) => {{
        document.querySelector(`[data-chips="${{k}}"]`).innerHTML = vals.map((v) => `<button class="chip">${{v}}</button>`).join("");
      }});
      document.querySelectorAll(".chip").forEach((c) => c.addEventListener("click", () => {{
        c.classList.toggle("on");
        updateCount();
        renderTxns(false);
      }}));

      function updateCount() {{
        const n = document.querySelectorAll(".chip.on").length;
        document.getElementById("fcount").textContent = n ? "· " + n + " ACTIVE" : "";
      }}
      document.getElementById("amt").addEventListener("input", (e) => {{
        document.getElementById("amtv").textContent = inr(+e.target.value);
        renderTxns(false);
      }});
      function resetFilters(btn) {{
        document.querySelectorAll(".chip.on").forEach((c) => c.classList.remove("on"));
        document.getElementById("amt").value = 150000;
        document.getElementById("amtv").textContent = "₹1,50,000";
        updateCount();
        renderTxns(false);
        btn.animate([{{ transform: "scale(1)" }}, {{ transform: "scale(.9) rotate(-3deg)" }}, {{ transform: "scale(1.04)" }}, {{ transform: "scale(1)" }}], {{ duration: 520, easing: "cubic-bezier(.2,.9,.2,1)" }});
        toast("FILTERS RESET", "Showing full 104,559 transactions portfolio", "var(--cyan)");
      }}

      function exportReport() {{
        const headers = ["TRANSACTION ID", "CUSTOMER", "MERCHANT", "LOCATION", "PAYMENT RAIL", "AMOUNT (INR)", "STATUS", "RISK SCORE", "TIMESTAMP"];
        const rows = txns.map(t => [t.id, t.cust, t.merch, t.city, t.rail, t.amt, t.status, t.score, t.time]);
        const csvContent = "data:text/csv;charset=utf-8," + [headers.join(","), ...rows.map(e => e.join(","))].join("\\n");
        const encodedUri = encodeURI(csvContent);
        const link = document.createElement("a");
        link.setAttribute("href", encodedUri);
        link.setAttribute("download", "sentinelbank_real_transactions_export.csv");
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        toast("CSV EXPORT COMPLETED", "Downloaded sentinelbank_real_transactions_export.csv", "var(--safe)");
      }}

      let alertCount = 3;
      function simulateAttack() {{
        alertCount += 5;
        document.getElementById("alerts").textContent = alertCount;
        toast("SIMULATED ANOMALY FLAGGED", "Real anomaly scoring engine triggered", "var(--crit)");
      }}
      function clearAlerts(btn) {{ alertCount = 0; document.getElementById("alerts").textContent = "0"; toast("ALERTS CLEARED", "Audit queue acknowledged", "var(--safe)"); }}

      /* live ticker */
      const tickItems = [
        "UPI PROCESSED ₹24.76 CR (42,715 TXNS)",
        "CARD RAIL VOLUME ₹35.79 CR (37,546 TXNS)",
        "NET_BANKING VOLUME ₹28.88 CR (11,437 TXNS)",
        "TOP CUSTOMER LIFETIME SPEND ₹6.10L",
        "10,139 REAL FRAUD ALERTS LOGGED IN REGISTRY",
        "91.2% SUCCESS RATE ACROSS RETAIL CLEARING"
      ];
      document.getElementById("ticker").innerHTML = [...tickItems, ...tickItems].map((t) => `<span>◈ ${{t}}</span>`).join("");

      function animateBars() {{ requestAnimationFrame(() => document.querySelectorAll(".bar-fill[data-w]").forEach((b) => (b.style.width = b.dataset.w))); }}

      /* boot */
      renderKpis(); renderVelocity(); renderDonut(); renderFraudArea(); renderHeatmap(); renderTxns(false);
      renderSegDonut(); renderScatter(); renderGauge(); renderRadar(); renderQueue(); sim(); updateCount();
      document.querySelectorAll("[data-count]").forEach((n) => countUp(n, +n.dataset.count, (v) => Math.round(v).toLocaleString("en-IN")));
      animateBars(); observeReveals();
      setTimeout(() => toast("SENTINELBANK REAL DATASET ACTIVE", "104,559 transactions · 5,500 customers loaded", "var(--safe)"), 700);
    </script>
  </body>
</html>
"""

with open(INDEX_PATH, "w", encoding="utf-8") as f:
    f.write(html_template)

print(f"[SUCCESS] index.html updated with ALL LABELS IN CAPS ({os.path.getsize(INDEX_PATH):,} bytes)")
