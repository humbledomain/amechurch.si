# The AME Church — study console

A companion for members, seekers, officers, students and pastors of the African Methodist Episcopal Church. 372 subjects across faith, history, the Book of Discipline, worship, ministry and daily life, wired to a Claude-powered guide.

> God our Father · Christ our Redeemer · Holy Spirit our Comforter · Humankind our Family

The Anthropic API is called **only from the backend** (`api/chat.js`); the key never reaches the browser.

## Deploy: GitHub → Vercel

1. **Unzip and create a repo.** Don't upload the zip itself — GitHub's web uploader won't unpack it.
   ```
   git init && git add -A && git commit -m "initial"
   git remote add origin <your-repo-url>
   git push -u origin main
   ```
2. On Vercel: **Add New → Project → import the repo.** Framework preset **Other**. No build command, no output directory.
3. **Settings → Environment Variables → add `ANTHROPIC_API_KEY`**, then redeploy.
4. Add your domain, then run **`python3 set-domain.py yourdomain.org`** and commit. **Link previews stay blank until you do this.**
5. Paste the live URL into a text message to confirm the share card appears.

Netlify works too — `netlify.toml` is included; same environment variable.

## The six sections

| Section | Covers |
|---|---|
| **Faith** | The creeds, the Twenty-Five Articles, Wesleyan grace, the sacraments, last things, and theology in the Black church |
| **History** | The Free African Society and the 1787 walkout, Richard and Sarah Allen, Mother Bethel, 1816, Jarena Lee, Payne, Turner, abolition and civil rights, the schools, the missions, Mother Emanuel, the church today |
| **Discipline** | Episcopal polity, the Book of Discipline, the conferences, orders of ministry, the local boards, membership, finance and property |
| **Worship** | The AME order of service, hymnody from Allen's 1801 hymnal to the mass choir, the preaching tradition, prayer, the church year, the rites |
| **Ministry** | WMS, Lay Organization, YPD, Sons of Allen, Christian education, missions, pastoral care, justice ministry, church growth |
| **Life** | Following Christ, character, hard seasons, home and family, faith and society, and the honest questions people actually ask |

## Voice

The Guide speaks from inside the tradition — warm, reverent, exceptionally kind, and never shaming anyone for what they don't know. Scripture is quoted with chapter and verse. Answers draw on the Articles of Religion, the creeds, the Book of Discipline, the AME Hymnal and the Wesleyan heritage of prevenient, justifying and sanctifying grace.

**On church law it teaches but does not rule.** It explains how the connection actually works, then says plainly that the Discipline is the authority and a binding answer comes from your pastor, presiding elder or bishop.

History is told truthfully and with dignity — candid about the church's failures as well as its glory, and careful and grave with slavery, Jim Crow, racial violence and Mother Emanuel. It never pressures or manipulates, speaks of other churches with respect, and points toward pastoral and professional help when someone is in crisis.

## Features

- **Every Scripture citation opens the passage.** "Romans 8:28" becomes a link; the text appears in a pane beside the conversation, with four public-domain translations to switch between (WEB, KJV, ASV, BBE).
- **The church year, computed locally.** Advent through Ordinary Time, Ash Wednesday, Holy Week, Easter, Ascension, Pentecost, plus Founder's Day and Watch Night — calculated in the browser with the standard Easter algorithm, so it needs no network and never breaks.
- **Depth buttons** (Novice / Adept / Scholar / Guru) generate a real question at that level for the selected subject, then answer it.
- **Pray** builds a guided prayer time; **Devotional** builds a full devotional reading. Both draw on the current subject *and* your conversation.
- **Library** — conversations save automatically, passages can be starred, notes attach per subject, and seven-day study plans track your progress. All in your browser; nothing is uploaded.
- **⌘K** searches every subject, saved passage and command. **⌘\\** opens the passage pane. **/** filters the index. **?** shows display settings.
- Voice dictation, file and image attachments, read-aloud, markdown export, night mode, adjustable density and reading size.
- Answers stream with an 8192-token budget and auto-continue if the model runs long, so replies are never cut off.

## Third-party services

| service | used for | if it's down |
|---|---|---|
| [bible-api.com](https://bible-api.com) | Scripture passages, public-domain translations | the passage pane shows an error; everything else is unaffected |

The church calendar needs no service at all — it is computed in the browser.

## Editing

- **Subjects** — the section arrays at the top of the script in `index.html` (`FAITH_CATS`, `HISTORY_CATS`, …).
- **The Guide** — `BASE_SYS`, `REALM_SYS` and `RITE_SYS` hold the system prompts.
- **Brand** — five vector sources in `brand/`; re-run `python3 build-icons.py` (needs `cairosvg` + `pillow`) after any edit.

## Verified

Every control is exercised by an automated harness that loads the real page in a headless DOM and clicks it: **78/78 checks pass with no runtime errors**, including the failure path when the API returns an error.

## Local development

Run `vercel dev` (or `netlify dev`) with `ANTHROPIC_API_KEY` in your environment.
