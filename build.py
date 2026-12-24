# -*- coding: utf-8 -*-
"""Build the Persona 4 Revival fan guide site.

Pages: / , /release-date/ , /story/ , /gameplay/ , /platforms/ ,
       /about/ , /contact/ , /privacy-policy/ , /terms/
Facts: Steam appdetails (appid 2963950, fetched 18 Dec 2026), SEGA press release 8 Jun 2026,
SEGA Asia product page, p4re.jp spec.
"""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://persona4-revival.395632882.workers.dev"

# Steam CDN screenshots (public store assets)
A = "https://shared.akamai.steamstatic.com/store_item_assets/steam/apps/2963950/"
S1 = A + "1a2103393ff9f370ba9c95affa6713a8436f9f29/ss_1a2103393ff9f370ba9c95affa6713a8436f9f29.1920x1080.jpg?t=1797468185"
S2 = A + "b1067b2b3050db914ec8ec3d83fd6287edbe912c/ss_b1067b2b3050db914ec8ec3d83fd6287edbe912c.1920x1080.jpg?t=1797468185"
S3 = A + "8a7ca2c4bcee42c742d4435d43bb965dea1a3b33/ss_8a7ca2c4bcee42c742d4435d43bb965dea1a3b33.1920x1080.jpg?t=1797468185"
S4 = A + "7b521c7e2ac7b823b1295d6af8c238553811218a/ss_7b521c7e2ac7b823b1295d6af8c238553811218a.1920x1080.jpg?t=1797468185"

CSS = r"""
:root{--bg:#0f0d0a;--bg2:#14110b;--panel:#16130c;--panel2:#1e1a10;--line:#332c18;--line2:#4a401f;--ink:#f7f2de;--muted:#bcb391;--dim:#8a8164;--accent:#f5c542;--accent2:#e2502c;--mono:ui-monospace,"SFMono-Regular",Menlo,Consolas,monospace}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--ink);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;line-height:1.68;font-size:16px;background-image:radial-gradient(circle at 85% -8%,rgba(245,197,66,.10),transparent 46%),repeating-linear-gradient(0deg,rgba(51,44,24,.22) 0 1px,transparent 1px 70px)}
a{color:var(--accent)}
.wrap{max-width:1060px;margin:0 auto;padding:0 22px}
header.hud{position:sticky;top:0;z-index:50;background:rgba(15,13,10,.95);border-bottom:2px solid var(--accent)}
header.hud .wrap{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:12px 22px;flex-wrap:wrap}
.brand{font-size:17px;font-weight:800;letter-spacing:-.2px;text-decoration:none;color:var(--ink);white-space:nowrap}
.brand b{color:var(--accent);font-weight:900}
.brand span{color:var(--dim);font-family:var(--mono);font-size:10px;letter-spacing:.2em;margin-left:7px;font-weight:400}
nav.main a{font-family:var(--mono);font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);text-decoration:none;margin-left:15px;padding-bottom:2px;border-bottom:2px solid transparent}
nav.main a:hover,nav.main a.on{color:var(--accent);border-bottom-color:var(--accent)}
.hero{position:relative;height:450px;overflow:hidden;border-bottom:2px solid var(--accent)}
.hero img{width:100%;height:100%;object-fit:cover;display:block}
.hero .shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(15,13,10,.15) 0%,rgba(15,13,10,.5) 42%,rgba(15,13,10,.97) 100%)}
.hero .htxt{position:absolute;left:0;right:0;bottom:0}
.hero .htxt .wrap{padding-bottom:26px}
.kicker{font-family:var(--mono);font-size:11px;letter-spacing:.2em;color:var(--accent);text-transform:uppercase;margin-bottom:8px}
.hero h1{font-size:38px;line-height:1.16;letter-spacing:-.8px;max-width:880px;text-shadow:0 2px 20px rgba(0,0,0,.85);font-weight:800}
.hero p.lede{margin-top:10px;max-width:780px;color:#e4dcc2}
main{padding-bottom:20px}
.crumbs{font-family:var(--mono);font-size:11px;letter-spacing:.08em;color:var(--dim);padding:20px 0 0;text-transform:uppercase}
.crumbs a{color:var(--muted);text-decoration:none}
.crumbs a:hover{color:var(--accent)}
.pagehead{padding:10px 0 6px}
.pagehead h1{font-size:33px;line-height:1.18;letter-spacing:-.6px;margin-bottom:10px;font-weight:800}
.lede{color:var(--muted);font-size:17px;max-width:780px}
section.blk{margin:36px 0}
h2{font-size:24px;letter-spacing:-.4px;color:var(--ink);margin-bottom:12px;display:flex;align-items:baseline;gap:10px;font-weight:800}
h2 .idx{font-family:var(--mono);font-size:11px;letter-spacing:.14em;color:var(--accent);font-weight:400}
h3{font-size:17px;margin:20px 0 6px;color:var(--ink)}
p{color:var(--muted);margin-bottom:12px}
p b,li b,td b{color:var(--ink)}
ul,ol{color:var(--muted);padding-left:20px;margin-bottom:12px}
li{margin-bottom:6px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(146px,1fr));gap:8px;margin:22px 0 0}
.fact{background:var(--panel);border:1px solid var(--line);padding:13px 14px;position:relative}
.fact::before{content:"";position:absolute;left:0;top:0;width:4px;height:100%;background:var(--accent)}
.fact b{display:block;font-size:19px;color:var(--accent);line-height:1.3;font-weight:800;letter-spacing:-.2px}
.fact span{font-size:12px;color:var(--dim);display:block;margin-top:2px}
.panel{background:var(--panel);border:1px solid var(--line);padding:18px 20px;margin:14px 0;position:relative}
.panel::before{content:"";position:absolute;left:-1px;top:-1px;width:10px;height:10px;border-left:2px solid var(--accent);border-top:2px solid var(--accent)}
.panel::after{content:"";position:absolute;right:-1px;bottom:-1px;width:10px;height:10px;border-right:2px solid var(--accent);border-bottom:2px solid var(--accent)}
.note{border-left:3px solid var(--accent2);background:#1d130d;padding:11px 15px;font-size:14px;color:#eed3c0;margin:14px 0}
.note b{color:#ffb897}
table{width:100%;border-collapse:collapse;font-size:14.5px;margin:12px 0 18px;background:var(--panel)}
th,td{text-align:left;padding:9px 11px;border-bottom:1px solid var(--line);vertical-align:top}
th{font-family:var(--mono);font-size:11px;text-transform:uppercase;letter-spacing:.8px;color:var(--dim);background:var(--panel2);font-weight:600;white-space:nowrap}
td:first-child{white-space:nowrap}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:10px;margin-top:14px}
.card{display:block;text-decoration:none;background:var(--panel);border:1px solid var(--line);padding:16px 18px;transition:border-color .12s,transform .12s}
.card:hover{border-color:var(--accent);transform:translateY(-2px)}
.card b{display:block;color:var(--accent);font-size:18px;margin-bottom:4px;font-weight:800}
.card span{display:block;color:var(--muted);font-size:14px}
.card em{display:block;font-style:normal;color:var(--dim);font-family:var(--mono);font-size:10.5px;letter-spacing:.08em;margin-top:8px;text-transform:uppercase}
.gallery{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:10px;margin-top:14px}
.gallery figure{background:var(--panel);border:1px solid var(--line)}
.gallery img{width:100%;aspect-ratio:16/9;object-fit:cover;display:block}
.gallery figcaption{font-family:var(--mono);font-size:10.5px;letter-spacing:.06em;color:var(--dim);padding:8px 10px;text-transform:uppercase}
.btnrow{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.btn{display:inline-block;font-family:var(--mono);font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:#1a1508;background:var(--accent);border:1px solid var(--accent);padding:10px 16px;text-decoration:none;font-weight:700}
.btn:hover{background:transparent;color:var(--accent)}
.btn.alt{background:transparent;color:var(--muted);border-color:var(--line2);font-weight:400}
.btn.alt:hover{color:var(--ink);background:var(--panel2)}
.src{font-family:var(--mono);font-size:10px;letter-spacing:.06em;border:1px solid var(--line2);color:var(--dim);padding:1px 5px;white-space:nowrap;text-transform:uppercase}
details.faq{border-bottom:1px solid var(--line);padding:12px 0}
details.faq summary{cursor:pointer;color:var(--ink);font-weight:700;font-size:15.5px;list-style:none}
details.faq summary::before{content:"+ ";color:var(--accent);font-family:var(--mono)}
details.faq[open] summary::before{content:"− "}
details.faq p{margin:8px 0 0;font-size:14.5px}
.tci{display:flex;gap:14px;align-items:flex-start;border-bottom:1px dashed var(--line);padding:14px 0}
.tci .yr{font-size:26px;color:var(--accent);min-width:72px;line-height:1.1;font-weight:900;letter-spacing:-1px}
.tci b{display:block;color:var(--ink);font-size:16px}
.tci span{display:block;color:var(--muted);font-size:14.5px}
.legal{max-width:820px}
.legal h2{font-size:20px;margin:26px 0 8px}
.legal p,.legal li{font-size:15.5px}
.legal .updated{font-family:var(--mono);font-size:11px;letter-spacing:.08em;color:var(--dim);margin-bottom:18px;text-transform:uppercase}
.legal .box{background:var(--panel);border:1px solid var(--line);padding:14px 16px;margin:14px 0}
.legal-links a{color:var(--muted)}
footer{border-top:2px solid var(--accent);margin-top:52px;padding:22px 0 40px;font-family:var(--mono);font-size:11.5px;color:var(--dim)}
footer p{margin-bottom:8px;font-size:11.5px;color:var(--dim)}
footer a{color:var(--muted)}
@media(max-width:720px){
  .hero{height:350px}
  .hero h1{font-size:26px}
  .pagehead h1{font-size:25px}
  header.hud .wrap{padding:10px 14px}
  nav.main a{margin-left:10px;font-size:10.5px}
  .wrap{padding:0 14px}
  td:first-child{white-space:normal}
}
"""


def page(slug, title, desc, body, active=""):
    labels = {"c1": "Release", "c2": "Story", "c3": "Gameplay", "c4": "Platforms"}
    links = "".join('<a href="/%s/"%s>%s</a>' % (s, ' class="on"' if k == active else "", labels[k]) for k, s in [("c1", "release-date"), ("c2", "story"), ("c3", "gameplay"), ("c4", "platforms")])
    nav = '<header class="hud"><div class="wrap"><a class="brand" href="/"><b>P4 REVIVAL</b><span>INVESTIGATION FILE</span></a><nav class="main">%s</nav></div></header>' % links
    canonical = BASE + ("/" if slug == "" else "/" + slug + "/")
    footer = """<footer>
  <div class="wrap">
    <p>Unofficial fan guide for Persona 4 Revival (ATLUS / SEGA, 2027). Not affiliated with or endorsed by ATLUS or SEGA.</p>
    <p>Sources: <a href="https://store.steampowered.com/app/2963950/" rel="nofollow noopener" target="_blank">Steam store page</a> and appdetails API (app 2963950, fetched 18 Dec 2026); <a href="https://www.sega.co.jp/en/release/260608_4.html" rel="nofollow noopener" target="_blank">SEGA press release, 8 Jun 2026</a>; <a href="https://asia.sega.com/p4r/en" rel="nofollow noopener" target="_blank">SEGA Asia product page</a>; <a href="https://p4re.jp/" rel="nofollow noopener" target="_blank">p4re.jp</a>. Screenshots belong to ATLUS / SEGA and are shown via Steam's public CDN.</p>
    <p class="legal-links"><a href="/about/">About</a> · <a href="/contact/">Contact</a> · <a href="/privacy-policy/">Privacy Policy</a> · <a href="/terms/">Terms</a></p>
    <p>Game releases 18 February 2027 (Switch 2 on 20 May 2027); details may change before launch — check the official site.</p>
  </div>
</footer>"""
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="ga4-id" content="G-PBF5QXDZEJ">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<style>
%s
</style>
</head>
<body>
%s
<main>
%s
</main>
%s
<script src="/cookie-consent.js" defer></script>
<script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{"token": "6ce186da5d504e9d883d2b7385bfe96b"}'></script>
</body>
</html>
""" % (title, desc, canonical, CSS, nav, body, footer)


def crumbs(label):
    return '<nav class="crumbs" aria-label="Breadcrumb"><a href="/">P4 Revival Investigation File</a> / %s</nav>' % label


def more(links):
    cards = "\n".join('<a class="card" href="%s"><b>%s</b><span>%s</span></a>' % (u, t, d) for (u, t, d) in links)
    return '<section class="blk"><h2><span class="idx">→</span> More from the file</h2><div class="cards">%s</div></section>' % cards


# ===========================================================================
# HOME
# ===========================================================================
home_body = """
<div class="hero">
  <img src="%s" alt="Persona 4 Revival — official artwork from the Steam store page" fetchpriority="high">
  <div class="shade"></div>
  <div class="htxt">
    <div class="wrap">
      <div class="kicker">Investigation File · Release 18 Feb 2027 · Updated 24 December 2026</div>
      <h1>Persona 4 Revival — Release Date, Story, Gameplay &amp; Platforms</h1>
      <p class="lede">ATLUS remakes Persona 4 Golden for a modern generation: back to Inaba, the Midnight Channel, and the Investigation Team — on PS5, Xbox, PC and Game Pass from 18 February 2027 (Switch 2 on 20 May). Everything confirmed so far in one file.</p>
    </div>
  </div>
</div>

<div class="wrap">

  <div class="facts">
    <div class="fact"><b>18 Feb 2027</b><span>Release date</span></div>
    <div class="fact"><b>PS5 · Xbox · PC</b><span>+ Game Pass day one</span></div>
    <div class="fact"><b>Switch 2</b><span>20 May 2027</span></div>
    <div class="fact"><b>¥298</b><span>Steam (China) standard</span></div>
    <div class="fact"><b>ATLUS</b><span>P-Studio · SEGA publisher</span></div>
    <div class="fact"><b>RPG · 1 player</b><span>Turn-based · life sim</span></div>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>What is Persona 4 Revival?</h2>
    <p><b>Persona 4 Revival</b> is a full remake of <b>Persona 4 Golden</b> from <b>ATLUS</b> (P-Studio), published by SEGA. It keeps the original story and reworks visuals, UI, battles, events and cutscenes for the modern era — with new content and quality-of-life features. The game launches <b>18 February 2027</b> on PS5, Xbox Series X|S, Windows, Steam, and Xbox Game Pass day one; the <b>Nintendo Switch 2</b> version arrives <b>20 May 2027</b>.</p>
    <p>The setup: you are a high-school student who moves to <b>Inaba</b>, a quiet town in rural Japan, for a year. Rumours speak of the <b>Midnight Channel</b> — a mysterious broadcast that only appears on rainy nights. When people start disappearing and a corpse is found, you and your new friends form an <b>Investigation Team</b> to uncover the truth, awakening the power called <b>Persona</b> to face the Shadows.</p>
    <div class="note"><b>Pre-release page.</b> Facts here come from ATLUS/SEGA announcements, the official site and the Steam store as of 24 December 2026. Anything not officially confirmed is left out — check the official site for final details. <b>24 Dec update:</b> ATLUS says Persona 4 Revival has passed <b>2 million wishlists</b> — the most wishlisted Persona game of all time.</div>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Investigation file</h2>
    <div class="cards">
      <a class="card" href="/release-date/"><b>Release date &amp; editions</b><span>18 Feb 2027 + Switch 2 on 20 May; standard, Deluxe, Premium and LIMITED BOX; pre-order BGM bonus.</span><em>release date · editions</em></a>
      <a class="card" href="/story/"><b>Story &amp; cast</b><span>Inaba, the Midnight Channel and the Investigation Team — plus the Japanese and English voice cast.</span><em>story · cast</em></a>
      <a class="card" href="/gameplay/"><b>Gameplay</b><span>Turn-based battles, Personas and fusion, a year of school life, and the remake's upgrades.</span><em>gameplay</em></a>
      <a class="card" href="/platforms/"><b>Platforms &amp; Game Pass</b><span>PS5, Xbox, Windows, Steam, Switch 2, Game Pass day one, languages and audio notes.</span><em>platforms</em></a>
      <a class="card" href="/system-requirements/"><b>PC system requirements</b><span>Windows 11, 16 GB RAM, 65 GB; min GTX 1070 vs recommended RTX 3070 Ti.</span><em>pc specs</em></a>
    </div>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Official screenshots</h2>
    <div class="gallery">
      <figure><img src="%s" alt="Persona 4 Revival screenshot — official image from the Steam store page" loading="lazy"><figcaption>Official screenshot — PERSONA 4 REVIVAL</figcaption></figure>
      <figure><img src="%s" alt="Persona 4 Revival screenshot — official image from the Steam store page" loading="lazy"><figcaption>Official screenshot — PERSONA 4 REVIVAL</figcaption></figure>
      <figure><img src="%s" alt="Persona 4 Revival screenshot — official image from the Steam store page" loading="lazy"><figcaption>Official screenshot — PERSONA 4 REVIVAL</figcaption></figure>
      <figure><img src="%s" alt="Persona 4 Revival screenshot — official image from the Steam store page" loading="lazy"><figcaption>Official screenshot — PERSONA 4 REVIVAL</figcaption></figure>
    </div>
    <p style="margin-top:10px;font-size:12.5px;color:var(--dim)">Screenshots from the official Steam store page (ATLUS / SEGA).</p>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>Quick answers</h2>
    <details class="faq"><summary>When does Persona 4 Revival release?</summary><p>18 February 2027 on PS5, Xbox Series X|S, Windows and Steam (and Xbox Game Pass day one). The Nintendo Switch 2 version follows on 20 May 2027.</p></details>
    <details class="faq"><summary>How many wishlists does Persona 4 Revival have?</summary><p>Over <b>2 million</b> as of 24 December 2026 — ATLUS says that makes it the most wishlisted Persona game of all time. Persona 4 Golden was the first Persona game released on Steam.</p></details>
    <details class="faq"><summary>Is it on Xbox Game Pass?</summary><p>Yes — SEGA announced Game Pass for launch day on Xbox and PC.</p></details>
    <details class="faq"><summary>Is it a remake or a remaster?</summary><p>A full remake of Persona 4 Golden: enhanced graphics, UI, combat and cutscenes, plus added content and quality-of-life features. The story line stays the same.</p></details>
    <details class="faq"><summary>Does it have Chinese?</summary><p>Yes — subtitles in Simplified and Traditional Chinese. Chinese voice audio is scheduled to be added via a post-launch update (per SEGA Asia).</p></details>
    <details class="faq"><summary>Is there a pre-order bonus?</summary><p>Yes: the <b>P3R &amp; P5R Extra BGM Set</b> — six tracks from Persona 3 Reload and Persona 5 Royal playable in-game. Buying before the regional deadline (17 Feb 2027) includes it.</p></details>
    <details class="faq"><summary>Do I need to have played a Persona game before?</summary><p>No. ATLUS positions the remake as an entry point for newcomers as well as a return for fans.</p></details>
  </section>

</div>
""" % (S1, S2, S3, S4, S1)

home_html = page(
    "",
    "Persona 4 Revival Guide (2027) — Release, Story & Gameplay",
    "Persona 4 Revival releases 18 Feb 2027 on PS5, Xbox, PC, Steam and Game Pass; Switch 2 on 20 May. Story, cast, gameplay, editions and prices.",
    home_body,
)

# ===========================================================================
# RELEASE DATE
# ===========================================================================
rel_body = """
<div class="wrap">
""" + crumbs("Release date") + """
  <div class="pagehead">
    <h1>Persona 4 Revival Release Date, Price &amp; Editions</h1>
    <p class="lede">Persona 4 Revival releases 18 February 2027, with the Switch 2 version on 20 May 2027. Here are the dates, the editions, the prices announced and the pre-order bonus — checked 24 December 2026. ATLUS says the game has passed 2 million wishlists (24 December 2026), the most of any Persona game.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>Dates &amp; basics</h2>
    <table>
      <tbody>
        <tr><td><b>Release date</b></td><td><b>18 February 2027</b> (PS5, Xbox Series X|S, Windows, Steam, Xbox Game Pass)</td></tr>
        <tr><td><b>Switch 2 release</b></td><td>20 May 2027</td></tr>
        <tr><td><b>Developer / publisher</b></td><td>ATLUS (P-Studio) / SEGA</td></tr>
        <tr><td><b>Genre</b></td><td>RPG — turn-based battles + high-school life simulation</td></tr>
        <tr><td><b>Players</b></td><td>1</td></tr>
        <tr><td><b>Rating</b></td><td>CERO B (12+) in Japan</td></tr>
        <tr><td><b>Pre-order bonus</b></td><td><b>P3R &amp; P5R Extra BGM Set</b> — 6 tracks from Persona 3 Reload and Persona 5 Royal (obtainable by purchasing before 17 Feb 2027; deadline varies by region)</td></tr>
        <tr><td><b>Steam App ID</b></td><td>2963950</td></tr>
      </tbody>
    </table>
    <div class="btnrow">
      <a class="btn" href="https://store.steampowered.com/app/2963950/" rel="nofollow noopener" target="_blank">View on Steam →</a>
      <a class="btn alt" href="/platforms/">Platforms &amp; Game Pass</a>
    </div>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Editions &amp; prices</h2>
    <table>
      <thead><tr><th>Edition</th><th>Price (Japan, inc. tax)</th><th>What's in it</th></tr></thead>
      <tbody>
        <tr><td><b>Standard</b></td><td>9,900 yen (physical &amp; digital)</td><td>Base game. (Steam China: ¥298.) Includes the pre-order BGM bonus if bought by the deadline.</td></tr>
        <tr><td><b>Digital Deluxe</b></td><td>11,880 yen</td><td>Digital base game + Velvet Costumes Set + 4 Persona sets.</td></tr>
        <tr><td><b>Digital Premium</b></td><td>13,640 yen</td><td>Digital base game + Velvet Costumes Set + P3R S.E.E.S. Costumes Set + P5R Phantom Thieves Costumes Set + 4 Persona sets + 2 BGM sets.</td></tr>
        <tr><td><b>LIMITED BOX</b></td><td>18,480 yen (PS5 physical only)</td><td>Shigenori Soejima-designed collector's box + Midnight Channel phone pouch + limited T-shirt + 48-page artbook + Velvet Costumes Set + PS5 physical base game. Sold in limited quantities.</td></tr>
      </tbody>
    </table>
    <p style="font-size:12.5px;color:var(--dim)">Prices from SEGA's 8 June 2026 announcement, p4re.jp and SEGA Asia. Regional pricing differs (Steam China ¥298 standard; other editions and regions — check your store).</p>
    <div class="note"><b>Note:</b> the Velvet Costumes Set is not sold separately. The pre-order BGM bonus deadline is 23:59 ET, 17 Feb 2027 per Steam; SEGA Asia lists 10:59 PM UTC+8 on 17 Feb 2027. Buy before your region's deadline.</div>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Pre-order bonus tracks</h2>
    <p><b>P3R &amp; P5R Extra BGM Set</b> — added to the game and selectable in-battle:</p>
    <ul>
      <li>Basement (P3R ver.) — dungeon BGM</li>
      <li>Heartful Cry — boss battle BGM</li>
      <li>After the Battle (P3R ver.) — result BGM</li>
      <li>The Whims of Fate — dungeon BGM</li>
      <li>Will Power — normal battle BGM</li>
      <li>Triumph — result BGM</li>
    </ul>
  </section>

  <section class="blk">
    <h2><span class="idx">04</span>Questions</h2>
    <details class="faq"><summary>Why does the Switch 2 version come later?</summary><p>SEGA lists 18 February 2027 for PS5 / Xbox Series X|S / Windows / Steam, and 20 May 2027 for Nintendo Switch 2. No reason has been given; both dates are official.</p></details>
    <details class="faq"><summary>Is there a physical version?</summary><p>Yes — physical copies are available for PS5 and Nintendo Switch 2 only (per SEGA Asia). Xbox and PC are digital.</p></details>
    <details class="faq"><summary>What does Game Pass include?</summary><p>The game is included with Xbox Game Pass at launch on Xbox and PC. Premium editions extras are not part of Game Pass unless stated by Xbox.</p></details>
  </section>

""" + more([
    ("/story/", "Story & cast", "Inaba, Midnight Channel and the Investigation Team."),
    ("/gameplay/", "Gameplay", "Turn-based battles, Personas and school life."),
    ("/platforms/", "Platforms", "Every platform, Game Pass and languages."),
]) + """
</div>
"""

release_html = page(
    "release-date",
    "Persona 4 Revival Release Date, Price & Editions",
    "Persona 4 Revival releases 18 February 2027 (Switch 2: 20 May) — Game Pass day one. Prices: 9,900 yen standard, 13,640 Premium, 18,480 LIMITED BOX.",
    rel_body, active="c1",
)

# ===========================================================================
# STORY
# ===========================================================================
story_body = """
<div class="wrap">
""" + crumbs("Story") + """
  <div class="pagehead">
    <h1>Persona 4 Revival Story, Setting &amp; Cast</h1>
    <p class="lede">A quiet rural town, a legend about a TV that shows your soulmate on rainy nights, and a string of murders. The official setup of Persona 4 Revival, plus the announced cast.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>Inaba and the Midnight Channel</h2>
    <p>You are a high-school student who moves to <b>Inaba</b>, a quiet, peaceful town in rural Japan, for a year. Legend has it that on rainy nights at midnight the <b>Midnight Channel</b> appears on your turned-off TV — and whoever appears on screen is your destined partner.</p>
    <p>Then the town is shaken: a <b>body is discovered</b>, and the rumours about the Midnight Channel start to sound less like legend. Together with the friends you make, you form the <b>Investigation Team</b> (the “self-proclaimed special investigation squad”) and begin to look into the murders and the disappearances tied to the channel.</p>
    <p>Through the TV world you face the <b>Shadows</b> — eerie beings born from people's hidden selves — and awaken the power called <b>Persona</b>. Your goal: rescue those who are still missing and stop more tragedies while finding the truth behind the chaos.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Two sides of one year</h2>
    <div class="tci"><div class="yr">01</div><div><b>High-school life</b><span>Classes, part-time jobs, clubs and sports, karaoke and romance. Every day is full of events; who you spend time with shapes the year.</span></div></div>
    <div class="tci"><div class="yr">02</div><div><b>The investigation</b><span>Cross into the Midnight Channel and explore the other world where Shadows wander, rescuing those who appear on the channel.</span></div></div>
    <p>How you spend your days and who you grow close to affects your growth and your Personas — and leads to multiple endings.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Cast</h2>
    <p>The Japanese voice cast announced for the main cast (from the official site) — English names in brackets:</p>
    <table>
      <thead><tr><th>Character</th><th>Japanese voice</th><th>Notes</th></tr></thead>
      <tbody>
        <tr><td><b>Protagonist</b> (Yu Narukami)</td><td>Daisuke Namikawa (浪川大輔)</td><td>The transfer student you play as; leader of the Investigation Team.</td></tr>
        <tr><td><b>Yosuke Hanamura</b> (花村陽介)</td><td>Showtaro Morikubo (森久保祥太郎)</td><td>—</td></tr>
        <tr><td><b>Chie Satonaka</b> (里中千枝)</td><td>Yui Horie (堀江由衣)</td><td>—</td></tr>
        <tr><td><b>Yukiko Amagi</b> (天城雪子)</td><td>Ami Koshimizu (小清水亜美)</td><td>—</td></tr>
        <tr><td><b>Kanji Tatsumi</b> (巽完二)</td><td>Tomokazu Seki (関智一)</td><td>—</td></tr>
        <tr><td><b>Rise Kujikawa</b> (久慈川りせ)</td><td>Rie Kugimiya (釘宮理恵)</td><td>—</td></tr>
        <tr><td><b>Teddie</b> (クマ / Kuma)</td><td>Kappei Yamaguchi (山口勝平)</td><td>—</td></tr>
        <tr><td><b>Naoto Shirogane</b> (白鐘直斗)</td><td>Romi Park (朴璐美)</td><td>—</td></tr>
      </tbody>
    </table>
    <div class="note"><b>Voice audio:</b> Japanese and English voiceovers are included at launch; Simplified Chinese voice audio is scheduled to be added in a post-launch update (per SEGA Asia).</div>
  </section>

""" + more([
    ("/gameplay/", "Gameplay", "Battles, Personas, fusion and the school year."),
    ("/release-date/", "Release date & editions", "Dates, prices and pre-order bonus."),
    ("/platforms/", "Platforms", "PS5, Xbox, PC, Switch 2 and Game Pass."),
]) + """
</div>
"""

story_html = page(
    "story",
    "Persona 4 Revival Story, Setting & Cast — Inaba",
    "Persona 4 Revival's story: a transfer student in Inaba, the Midnight Channel legend, a murder case and the Investigation Team. Cast list.",
    story_body, active="c2",
)

# ===========================================================================
# GAMEPLAY
# ===========================================================================
gameplay_body = """
<div class="wrap">
""" + crumbs("Gameplay") + """
  <div class="pagehead">
    <h1>Persona 4 Revival Gameplay — Battles, Personas &amp; School Life</h1>
    <p class="lede">A turn-based RPG wrapped around a year of small-town life. Here is how the official description lays out the systems, and what the remake changes.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>Turn-based battles — exploit weakness, all-out attack</h2>
    <ul>
      <li><b>Exploit enemy weaknesses</b> and gain the upper hand in turn-based fights.</li>
      <li>Unleash powerful <b>All-Out Attacks</b> when enemies are down.</li>
      <li><b>Master the strategic use of Personas</b> — acquire or fuse new ones and build your own battle style as you uncover the Midnight Channel's secrets.</li>
      <li>Face <b>Shadows</b>, the eerie manifestations of people's darker selves, in the other world behind the TV.</li>
    </ul>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Shape your year — school life and bonds</h2>
    <p>Between investigations, you live the life of a high-school student in Inaba: study, join a club or sport, work part-time, hang out with friends, maybe fall in love — and take exams.</p>
    <ul>
      <li><b>Every day is a choice:</b> sports, part-time jobs, school life and friendships all compete for your time.</li>
      <li><b>Bonds matter:</b> deepening relationships with the people you meet powers up your team and your Personas.</li>
      <li><b>Multiple endings:</b> the decisions you make through the year shape how your story ends.</li>
    </ul>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>What the remake adds</h2>
    <ul>
      <li><b>Full remake of Persona 4 Golden</b> — the original story stays, while visuals, UI, battles, events and cutscenes are rebuilt for modern hardware.</li>
      <li><b>Anime cutscenes produced by MAPPA</b> — updated animated scenes for the mystery.</li>
      <li><b>Added content and quality-of-life features</b> — the remake is billed as easier for newcomers and fresh for veterans.</li>
      <li><b>New music</b> — the “Shadow” trailer debuted a new track made for the remake; pre-ordering adds a P3R &amp; P5R BGM set.</li>
      <li><b>Costumes</b> — premium editions include Velvet Room, P3R S.E.E.S. and P5R Phantom Thieves costume sets.</li>
    </ul>
    <div class="note"><b>Not published yet:</b> the full skill list, dungeon layouts and exact battle-system details have not been detailed in official text. More will come from ATLUS before and after launch.</div>
  </section>

""" + more([
    ("/story/", "Story & cast", "Inaba and the Investigation Team."),
    ("/release-date/", "Release date & editions", "Prices and the pre-order bonus."),
    ("/platforms/", "Platforms", "Where to play and Game Pass."),
]) + """
</div>
"""

gameplay_html = page(
    "gameplay",
    "Persona 4 Revival Gameplay — Battles, Personas & School Life",
    "How Persona 4 Revival plays: turn-based battles, All-Out Attacks, Persona fusion, a year of Inaba school life and remake changes.",
    gameplay_body, active="c3",
)

# ===========================================================================
# PLATFORMS
# ===========================================================================
plat_body = """
<div class="wrap">
""" + crumbs("Platforms") + """
  <div class="pagehead">
    <h1>Persona 4 Revival Platforms, Game Pass &amp; Languages</h1>
    <p class="lede">Where Persona 4 Revival launches, what Xbox Game Pass includes, the Switch 2 delay, and the language details (including the Chinese-voice plan). Checked 24 December 2026.</p>
  </div>

  <section class="blk">
    <h2><span class="idx">01</span>Where to play</h2>
    <table>
      <thead><tr><th>Platform</th><th>Date</th><th>Notes</th></tr></thead>
      <tbody>
        <tr><td><b>PlayStation 5</b></td><td>18 Feb 2027</td><td>Physical and digital.</td></tr>
        <tr><td><b>Xbox Series X|S</b></td><td>18 Feb 2027</td><td>Digital; Game Pass day one.</td></tr>
        <tr><td><b>Windows (Xbox)</b></td><td>18 Feb 2027</td><td>Included with Xbox Game Pass for PC.</td></tr>
        <tr><td><b>PC (Steam)</b></td><td>18 Feb 2027</td><td>App 2963950; single-player; full controller support.</td></tr>
        <tr><td><b>Xbox Game Pass</b></td><td>Day one</td><td>Included at launch (Xbox and PC).</td></tr>
        <tr><td><b>Nintendo Switch 2</b></td><td><b>20 May 2027</b></td><td>Physical and digital. Comes later than the other platforms.</td></tr>
      </tbody>
    </table>
    <div class="note"><b>Not announced:</b> no PS4, Xbox One or original Nintendo Switch version has been announced. The remaining platforms are the ones listed above.</div>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>Steam listing details</h2>
    <table>
      <tbody>
        <tr><td><b>OS</b></td><td>Windows (Steam listing at the time of writing)</td></tr>
        <tr><td><b>Genre tags</b></td><td>Adventure, RPG</td></tr>
        <tr><td><b>Features</b></td><td>Single-player · full controller support · gamepad recommended · Steam Input API support</td></tr>
        <tr><td><b>Subtitles</b></td><td>English, French, Italian, German, Spanish (Spain), Japanese, Korean, Polish, Portuguese (Brazil), Russian, Simplified Chinese, Spanish (LatAm), Thai, Traditional Chinese, Turkish</td></tr>
        <tr><td><b>Audio</b></td><td>Japanese, English at launch; Simplified Chinese audio scheduled post-launch</td></tr>
        <tr><td><b>Price (Steam China)</b></td><td>¥298 standard</td></tr>
        <tr><td><b>Release</b></td><td>18 February 2027</td></tr>
      </tbody>
    </table>
    <div class="btnrow">
      <a class="btn" href="https://store.steampowered.com/app/2963950/" rel="nofollow noopener" target="_blank">View on Steam →</a>
      <a class="btn alt" href="/release-date/">Editions &amp; prices</a>
    </div>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>PC system requirements</h2>
    <p>From the game's Steam listing, checked 18 December 2026:</p>
    <table>
      <thead><tr><th>PC (Steam)</th><th>Minimum</th><th>Recommended</th></tr></thead>
      <tbody>
        <tr><td><b>OS</b></td><td>Windows 11 (64-bit)</td><td>Windows 11 (64-bit)</td></tr>
        <tr><td><b>CPU</b></td><td>Intel Core i7-10700K / AMD Ryzen 5 3600</td><td>Intel Core i7-12700K / AMD Ryzen 7 7700X</td></tr>
        <tr><td><b>RAM</b></td><td>16 GB</td><td>16 GB</td></tr>
        <tr><td><b>GPU</b></td><td>NVIDIA GeForce GTX 1070 8 GB / AMD Radeon RX 590 8 GB</td><td>NVIDIA GeForce RTX 3070 Ti 8 GB / AMD Radeon RX 6750 XT 12 GB</td></tr>
        <tr><td><b>DirectX / storage</b></td><td>DirectX 12 · 65 GB</td><td>DirectX 12 · 65 GB</td></tr>
        <tr><td><b>Target</b></td><td>1080p, Low settings @ 30 FPS</td><td>1080p, High settings @ 60 FPS</td></tr>
      </tbody>
    </table>
    <p style="font-size:12.5px;color:var(--dim)">Requires a CPU with SSE4.2 and AVX/AVX2 support, and DirectX 12 hardware level 12 with Shader Model 6.6+. Requirements can change before launch.</p>
  </section>

""" + more([
    ("/release-date/", "Release date & editions", "18 Feb 2027, editions and bonuses."),
    ("/gameplay/", "Gameplay", "Battles, fusion and school life."),
    ("/story/", "Story & cast", "Inaba and the Investigation Team."),
]) + """
</div>
"""

platforms_html = page(
    "platforms",
    "Persona 4 Revival Platforms, Game Pass & PC Specs",
    "Persona 4 Revival on PS5, Xbox Series X|S, Windows, Steam and Game Pass (day one); Switch 2 on 20 May 2027. Languages and PC requirements.",
    plat_body, active="c4",
)

# ===========================================================================
# LEGAL
# ===========================================================================
EMAIL = "a395632882@gmail.com"
UPD = "24 December 2026"

about_body = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">P4 Revival Investigation File</a> / About</nav>
  <h1>About P4 Revival Investigation File</h1>
  <p class="updated">Last updated: %s</p>
  <p><b>P4 Revival Investigation File</b> is an unofficial fan guide to <b>Persona 4 Revival</b>, the ATLUS remake of Persona 4 Golden, published by SEGA and releasing 18 February 2027.</p>
  <h2>What is on this site</h2>
  <ul>
    <li>Release dates (18 Feb 2027; Switch 2 on 20 May 2027), editions, prices and the pre-order BGM bonus.</li>
    <li>The story setup: Inaba, the Midnight Channel, the Investigation Team, and the announced cast.</li>
    <li>Gameplay as officially described: turn-based battles, Personas, school life and remake features.</li>
    <li>Platforms, Game Pass, languages and Steam details.</li>
  </ul>
  <h2>Where the information comes from</h2>
  <p>The game's Steam store page and public appdetails data (app 2963950), SEGA press releases and product pages, and the official Japanese site p4re.jp. Screenshots belong to ATLUS / SEGA and are shown via Steam's public CDN. Details are a snapshot of 18 December 2026 and may change before launch.</p>
  <h2>Who runs this site</h2>
  <p>An independent fan project. Not affiliated with, sponsored by or endorsed by ATLUS, P-Studio or SEGA. All names and images belong to their respective owners.</p>
</div>""" % UPD

contact_body = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">P4 Revival Investigation File</a> / Contact</nav>
  <h1>Contact</h1>
  <p class="updated">Last updated: %s</p>
  <p>Email is the best way to reach the site:</p>
  <div class="box"><b>Email:</b> <a href="mailto:%s">%s</a></div>
  <h2>Corrections</h2>
  <p>If a date, price, platform or detail is wrong or has changed, send the page URL, what should change and a public source. Corrections with a source are handled first.</p>
  <h2>Copyright and removal requests</h2>
  <p>Screenshots on this site come from the game's public Steam store page and belong to ATLUS / SEGA. Rights holders can email the address above and any request will be handled promptly.</p>
  <h2>Game support</h2>
  <p>This is a fan site and cannot help with purchases, refunds or bugs. Use SEGA / ATLUS / Steam / Xbox support for those.</p>
</div>""" % (UPD, EMAIL, EMAIL)

privacy_body = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">P4 Revival Investigation File</a> / Privacy Policy</nav>
  <h1>Privacy Policy</h1>
  <p class="updated">Last updated: %s</p>
  <p>This Privacy Policy explains how information is handled when you use P4 Revival Investigation File at <a href="/">persona4-revival.395632882.workers.dev</a> (the "Site"). By using the Site you agree to this policy.</p>
  <h2>1. What we collect</h2>
  <p><b>We do not require an account and do not ask for your name or email address.</b> Reading pages and following links happen in your browser. Our hosting provider (Cloudflare) processes standard technical data such as IP address, browser user agent, requested URL and timestamp in server logs for security, abuse prevention and aggregate traffic measurement.</p>
  <h2>2. Cookies</h2>
  <p>We do not set first-party cookies for accounts or tracking. Cloudflare may set strictly necessary security cookies to keep the Site safe.</p>
  <p>We also use Cloudflare Web Analytics, a cookieless measurement service that does not set cookies or collect personal identifiers; it reports aggregate visits, page views and performance.</p>
  <h2>3. Analytics and advertising</h2>
  <p>With your consent, the Site may use <b>Google Analytics</b> to measure traffic. The Site is free to use and may be supported by advertising; third-party vendors, including <b>Google</b>, use cookies to serve ads based on a user's prior visits to this website or other websites.</p>
  <ul>
    <li>Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this Site and/or other sites on the Internet.</li>
    <li>You may opt out of personalised advertising by visiting <a href="https://www.google.com/settings/ads" rel="nofollow noopener" target="_blank">Google Ads Settings</a>.</li>
    <li>You can also opt out of some third-party vendors' use of cookies for personalised advertising at <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a> or <a href="https://www.youronlinechoices.eu/" rel="nofollow noopener" target="_blank">youronlinechoices.eu</a> (EEA).</li>
    <li>Where required by law (EEA/UK), a consent prompt is shown before non-essential cookies are used; you can change your choice at any time via "Cookie settings" in the footer.</li>
  </ul>
  <h2>4. Links to other sites</h2>
  <p>The Site links to Steam, SEGA and other third parties. We are not responsible for their content or privacy practices; their own policies apply.</p>
  <h2>5. Your rights</h2>
  <p>Depending on where you live, you may have rights to access, correct or delete personal data held about you (for example under GDPR or the CCPA). We do not sell personal information. We hold no accounts or profiles; to make a request email <a href="mailto:%s">%s</a>.</p>
  <h2>6. Children</h2>
  <p>The Site is a general-audience information resource and is not directed at children under 13 (or under 16 in the EEA/UK). We do not knowingly collect personal information from children.</p>
  <h2>7. Changes to this policy</h2>
  <p>We may update this policy; the "Last updated" date will change and the revised version takes effect when posted.</p>
  <h2>8. Contact</h2>
  <p>Questions about this policy: <a href="mailto:%s">%s</a>.</p>
</div>""" % (UPD, EMAIL, EMAIL, EMAIL, EMAIL)

terms_body = """<div class="wrap legal">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">P4 Revival Investigation File</a> / Terms</nav>
  <h1>Terms of Use</h1>
  <p class="updated">Last updated: %s</p>
  <h2>1. Acceptance</h2>
  <p>By using P4 Revival Investigation File (the "Site") you agree to these Terms. If you do not agree, do not use the Site.</p>
  <h2>2. Independent fan site</h2>
  <p>The Site is an unofficial fan guide to Persona 4 Revival. It is not affiliated with, sponsored by or endorsed by ATLUS, P-Studio or SEGA. All game names, marks, images and screenshots remain the property of their respective owners.</p>
  <h2>3. Information only, no warranty</h2>
  <p>Details are compiled from public announcements and the Steam store page and reflect the date shown. The game is not yet released; prices, dates and features can change. The Site is provided "as is" without warranties of any kind. Verify on the official store pages before making a purchase.</p>
  <h2>4. Acceptable use</h2>
  <ul>
    <li>You may use the Site for personal reference and link to its pages.</li>
    <li>You may not scrape it at scale, overload it, or attempt to disrupt it.</li>
    <li>You may not present the Site as an official ATLUS or SEGA resource.</li>
  </ul>
  <h2>5. Third-party links and advertising</h2>
  <p>The Site links to third-party sites and may display third-party advertising. We are not responsible for third-party content or privacy practices. See the <a href="/privacy-policy/">Privacy Policy</a>.</p>
  <h2>6. Intellectual property</h2>
  <p>The Site design, layout and original text belong to the site operator. Third-party names, marks and images remain their owners'. You may quote short excerpts with a link back.</p>
  <h2>7. Limitation of liability</h2>
  <p>To the fullest extent permitted by law, the site operator is not liable for any loss or damage arising from use of, or reliance on, the Site.</p>
  <h2>8. Changes</h2>
  <p>We may update these Terms; the "Last updated" date will change and the revised version takes effect when posted.</p>
  <h2>9. Contact</h2>
  <p>Questions about these Terms: <a href="mailto:%s">%s</a>.</p>
</div>""" % (UPD, EMAIL, EMAIL)

about_html = page("about", "About — P4 Revival Investigation File", "About P4 Revival Investigation File: an unofficial fan guide to Persona 4 Revival (ATLUS / SEGA, 2027), its sources and disclaimer.", about_body)
contact_html = page("contact", "Contact — P4 Revival Investigation File", "Contact P4 Revival Investigation File: corrections and copyright requests.", contact_body)
privacy_html = page("privacy-policy", "Privacy Policy — P4 Revival Investigation File", "Privacy Policy for P4 Revival Investigation File: no accounts, server logs, Google Analytics and ads disclosures.", privacy_body)
terms_html = page("terms", "Terms of Use — P4 Revival Investigation File", "Terms of Use for P4 Revival Investigation File: independent fan site, information only, acceptable use and liability.", terms_body)

# ===========================================================================
# WRITE
# ===========================================================================
sysreq_body = """
<div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">P4 Revival Investigation File</a> / System requirements</nav>
  <div class="pagehead">
    <h1>Persona 4 Revival PC System Requirements</h1>
    <p class="lede">The Steam listing asks for Windows 11, 16 GB RAM and 65 GB of storage. Here are the official minimum and recommended specs, checked 19 December 2026.</p>
  </div>

  <div class="note"><b>Short answer:</b> minimum is an Intel Core i7-10700K / Ryzen 5 3600, 16 GB RAM and a GTX 1070 / RX 590 8GB for <b>1080p Low at 30 FPS</b>. Recommended: i7-12700K / Ryzen 7 7700X, 16 GB RAM and an RTX 3070 Ti 8GB / RX 6750 XT 12GB for <b>1080p High at 60 FPS</b>.</div>

  <section class="blk">
    <h2><span class="idx">01</span>Minimum vs recommended</h2>
    <table>
      <thead><tr><th>PC (Steam)</th><th>Minimum</th><th>Recommended</th></tr></thead>
      <tbody>
        <tr><td><b>OS</b></td><td>Windows 11 (64-bit)</td><td>Windows 11 (64-bit)</td></tr>
        <tr><td><b>CPU</b></td><td>Intel Core i7-10700K / AMD Ryzen 5 3600</td><td>Intel Core i7-12700K / AMD Ryzen 7 7700X</td></tr>
        <tr><td><b>RAM</b></td><td>16 GB</td><td>16 GB</td></tr>
        <tr><td><b>GPU</b></td><td>NVIDIA GTX 1070 8GB / AMD Radeon RX 590 8GB</td><td>NVIDIA RTX 3070 Ti 8GB / AMD Radeon RX 6750 XT 12GB</td></tr>
        <tr><td><b>DirectX</b></td><td>Version 12</td><td>Version 12</td></tr>
        <tr><td><b>Storage</b></td><td>65 GB available space</td><td>65 GB available space</td></tr>
        <tr><td><b>Target</b></td><td>1080p, Low settings @ 30 FPS</td><td>1080p, High settings @ 60 FPS</td></tr>
      </tbody>
    </table>
    <p style="font-size:12.5px;color:var(--dim)">From the game's Steam store page, checked 19 December 2026. Requires a CPU with SSE4.2 and AVX/AVX2 support, and DirectX 12 hardware level 12 with Shader Model 6.6+. Requirements can change before launch.</p>
  </section>

  <section class="blk">
    <h2><span class="idx">02</span>What to know before buying</h2>
    <ul>
      <li><b>Windows 11 (64-bit)</b> is listed at both tiers.</li>
      <li><b>16 GB RAM</b> at both tiers.</li>
      <li><b>65 GB</b> storage at both tiers.</li>
      <li>Release: 18 February 2027 (PS5, Xbox Series X|S, Windows, Steam, Xbox Game Pass day one); Nintendo Switch 2 on 20 May 2027.</li>
    </ul>
  </section>

  <section class="blk">
    <h2><span class="idx">03</span>Questions</h2>
    <details class="faq"><summary>Can I run it on Windows 10?</summary><p>The Steam listing requires Windows 11 (64-bit). Windows 10 is not listed.</p></details>
    <details class="faq"><summary>How much RAM and storage?</summary><p>16 GB RAM and 65 GB storage for both minimum and recommended.</p></details>
    <details class="faq"><summary>Is there a PC demo?</summary><p>No demo has been announced for Persona 4 Revival. The game launches 18 February 2027.</p></details>
  </section>

  <section class="blk">
    <h2><span class="idx">→</span> More from the file</h2>
    <div class="cards">
      <a class="card" href="/platforms/"><b>Platforms &amp; Game Pass</b><span>PS5, Xbox, Windows, Steam, Switch 2 and languages.</span></a>
      <a class="card" href="/release-date/"><b>Release date &amp; editions</b><span>18 Feb 2027, prices, pre-order BGM bonus.</span></a>
      <a class="card" href="/gameplay/"><b>Gameplay</b><span>Turn-based battles, Personas, school life.</span></a>
    </div>
  </section>
</div>
"""
sysreq_html = page("system-requirements", "Persona 4 Revival PC System Requirements (Steam)", "Persona 4 Revival PC specs: Windows 11, 65 GB, minimum i7-10700K / GTX 1070 / 16 GB RAM for 1080p 30 FPS; recommended i7-12700K / RTX 3070 Ti for 60 FPS.", sysreq_body)

pages = {
    "": home_html,
    "release-date": release_html,
    "story": story_html,
    "gameplay": gameplay_html,
    "platforms": platforms_html,
    "system-requirements": sysreq_html,
    "about": about_html,
    "contact": contact_html,
    "privacy-policy": privacy_html,
    "terms": terms_html,
}

for slug, content in pages.items():
    if slug == "":
        content = content.replace('<link rel="canonical"', '<meta name="google-site-verification" content="LRTWnyP-r-KyPCvdI5odzV0N4TjOH0VV7CWzH84ohv0" />\n<link rel="canonical"', 1)
    d = ROOT if slug == "" else os.path.join(ROOT, slug)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", slug or "/")

with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
    f.write("User-agent: *\nAllow: /\n\n# AI search and assistant crawlers are welcome\nUser-agent: GPTBot\nUser-agent: OAI-SearchBot\nUser-agent: ChatGPT-User\nUser-agent: ClaudeBot\nUser-agent: Claude-SearchBot\nUser-agent: PerplexityBot\nUser-agent: Google-Extended\nUser-agent: Applebot-Extended\nUser-agent: CCBot\nUser-agent: meta-externalagent\nUser-agent: Bytespider\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)

sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
      '  <url><loc>%s/</loc><lastmod>2026-12-19</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>' % BASE]
for s in ["release-date", "story", "gameplay", "platforms", "system-requirements"]:
    sm.append('  <url><loc>%s/%s/</loc><lastmod>2026-12-19</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>' % (BASE, s))
for s in ["about", "contact", "privacy-policy", "terms"]:
    sm.append('  <url><loc>%s/%s/</loc><lastmod>2026-12-19</lastmod><changefreq>monthly</changefreq><priority>0.3</priority></url>' % (BASE, s))
sm.append('</urlset>')
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write("\n".join(sm) + "\n")

with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8") as f:
    f.write("""# persona4-revival

Fan investigation file for **Persona 4 Revival** (ATLUS / SEGA, 18 Feb 2027; Switch 2 20 May 2027). Static site, 10 pages.

Live: https://persona4-revival.395632882.workers.dev/

| Path | Target keyword | Content |
|---|---|---|
| `/` | persona 4 revival | hub: facts, what it is, screenshots, FAQ |
| `/release-date/` | persona 4 revival release date | dates, editions & prices, pre-order BGM bonus |
| `/story/` | persona 4 revival story | Inaba, Midnight Channel, cast & voice actors |
| `/gameplay/` | persona 4 revival gameplay | battles, personas, school life, remake changes |
| `/platforms/` | persona 4 revival platforms | PS5/Xbox/Windows/Steam/Switch 2, Game Pass, languages |
| `/system-requirements/` | persona 4 revival system requirements | min/recommended PC specs |
| `/about/` `/contact/` `/privacy-policy/` `/terms/` | — | legal pages |

Data: Steam appdetails app 2963950 (steam_appdetails.json) + SEGA press 8 Jun 2026 + SEGA Asia product page + p4re.jp spec.
Rebuild: `python build.py`. Deploy: GitHub repo persona4-revival -> Cloudflare Workers.
""")
print("done")


# ================= GEO block (added 2026-12-22) =================
# Injects FAQPage / WebSite JSON-LD into every generated page and writes llms.txt.
# Runs on every `python build.py`, so structured data and llms.txt never go stale.
import glob, html, json, re

SITE_GEO = {
    "name": "Persona 4 Revival Investigation File",
    "tagline": "Guide to Persona 4 Revival, the ATLUS (P-Studio) remake of Persona 4 Golden: release date, story, gameplay, platforms and system requirements.",
    "facts": [
        "Developer: ATLUS (P-Studio); publisher: SEGA. Single-player RPG with turn-based battles and life-sim elements.",
        "Release date: 18 February 2027 on PS5, Xbox, PC and Xbox Game Pass (day one); Nintendo Switch 2 on 20 May 2027.",
        "Setting: Inaba, the Midnight Channel and the Investigation Team.",
        "Steam (China) standard edition: 298 yuan.",
        "ATLUS announced on 24 December 2026 that Persona 4 Revival passed 2 million wishlists, making it the most wishlisted Persona game of all time; Persona 4 Golden was the first Persona game released on Steam.",
    ],
    "note": "Independent fan guide, not affiliated with ATLUS or SEGA. Details are confirmed as of the date shown on the page; check the official store page before buying.",
}


def _geo_strip(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def _geo_faq_items(html_text):
    items = []
    for m in re.finditer(r'<details class="faq">\s*<summary>(.*?)</summary>\s*<p>(.*?)</p>\s*</details>', html_text, re.S):
        q, a = _geo_strip(m.group(1)), _geo_strip(m.group(2))
        if q and a:
            items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    for m in re.finditer(r'<div class="faq"[^>]*>\s*<h3>(.*?)</h3>\s*<p>(.*?)</p>\s*</div>', html_text, re.S):
        q, a = _geo_strip(m.group(1)), _geo_strip(m.group(2))
        if q and a:
            items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}})
    return items


_geo_pages = []
for _f in sorted(glob.glob(os.path.join(ROOT, "**", "index.html"), recursive=True)):
    _rel = os.path.relpath(_f, ROOT).replace("\\", "/")
    if _rel.startswith("archive/") or _rel.startswith("_") or _rel.startswith("."):
        continue
    _h = open(_f, encoding="utf-8").read()
    _slug = "" if _rel == "index.html" else _rel[:-len("/index.html")]
    _t = re.search(r"<title>(.*?)</title>", _h, re.S)
    _d = re.search(r'<meta name="description" content="(.*?)">', _h, re.S)
    _title = html.unescape(_t.group(1)).strip() if _t else _slug
    _desc = html.unescape(_d.group(1)).strip() if _d else ""
    _geo_pages.append((_slug, _title, _desc))
    if "application/ld+json" in _h:
        continue
    _blocks = []
    if _slug == "":
        _blocks.append({"@context": "https://schema.org", "@type": "WebSite", "name": SITE_GEO["name"],
                        "url": BASE + "/", "description": _desc, "inLanguage": "en"})
    _faqs = _geo_faq_items(_h)
    if _faqs:
        _blocks.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": _faqs})
    if _blocks:
        _ld = "\n".join('<script type="application/ld+json">%s</script>'
                        % json.dumps(b, ensure_ascii=False).replace("</", "<\\/") for b in _blocks)
        _h = _h.replace("</head>", _ld + "\n</head>", 1)
        open(_f, "w", encoding="utf-8", newline="\n").write(_h)

# ---- llms.txt ----
_ll = ["# " + SITE_GEO["name"], "", "> " + SITE_GEO["tagline"], "", "Key facts:", ""]
_ll += ["- " + x for x in SITE_GEO["facts"]]
_ll += ["", "## Pages", ""]
for _slug, _title, _desc in _geo_pages:
    _url = BASE + ("/" if _slug == "" else "/%s/" % _slug)
    _ll.append("- [%s](%s): %s" % (_title, _url, _desc))
_ll += ["", "## Notes", "",
        "- " + SITE_GEO["note"],
        "- Every page carries FAQPage JSON-LD mirrored from its visible FAQ; the home page also carries WebSite JSON-LD.",
        "- Rebuild: python build.py regenerates pages, sitemap.xml, JSON-LD and this llms.txt."]
with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8", newline="\n") as _lf:
    _lf.write("\n".join(_ll) + "\n")
print("GEO: JSON-LD injected, llms.txt written (%d pages)" % len(_geo_pages))
