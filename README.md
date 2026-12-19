# persona4-revival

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
