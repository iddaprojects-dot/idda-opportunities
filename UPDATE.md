# Weekly update runbook – IDDA Opportunities & Grants hub

This repository feeds two pages:
- **Opportunities for young people** (`data.json` → `youth` list) – https://idda-erasmus.com/opportunities/
- **Grants for organisations hub** (`grants.json`) – https://idda-erasmus.com/grants-for-organisations/ (internal, password-protected).

The old `org` list in `data.json` is **no longer shown** on the website. Do not add new organisation grants there (including Estonian ones); put them in `grants.json` (see Part B).

# Part A – data.json (youth)

The page https://idda-erasmus.com/opportunities/ loads `data.json` from this repository
(`https://raw.githubusercontent.com/iddaprojects-dot/idda-opportunities/main/data.json`).
If the file is missing or broken, the page falls back to the copy built into the page, so
**never push a file that fails `python3 tools/validate.py`**.

## Each weekly run

1. **Remove** every item whose `deadline` has passed (the page hides them anyway; keep the file clean).
2. **Re-check** items that are `st: upcoming / later / watch` and items closing in the next 30 days:
   if an official page now shows a fixed deadline, set `deadline` (ISO 8601 with offset) and drop `st`/`badge`;
   if a deadline was extended, update it.
3. **Search for new opportunities** (web search, official sources only: funder or programme websites,
   government, EU, Council of Europe, UN, embassies). Aggregators (fundsforNGOs, Opportunity Desk, etc.)
   may be used to *discover* calls, but every fact must be confirmed on the official page.
   - `org` (grants for NGOs): first **Türkiye** (ministries, development agencies e.g. BEBKA/SOGEP,
     TÜBİTAK, EU Delegation / ab.gov.tr / siviltoplumsektoru.ab.gov.tr, STGM, UNDP, Council of Europe Ankara,
     embassies and consulates in Ankara/Istanbul, Turkish foundations), then **Estonia** (KÜSK, HARNO,
     ESTDEV, KIK, Kultuurkapital, Integration Foundation, Nordic Council of Ministers, EEA/Norway Grants,
     CERV via KÜSK), then international/regional programmes open to NGOs in many countries.
   - `youth`: scholarships, leadership programmes and fellowships, startup accelerators,
     volunteering/travel, internships and trainings, open to young people internationally.
   - Prefer opportunities with a deadline at least 2 weeks away. Add at most ~10 new items per run.
4. Set `checked` to today's date (YYYY-MM-DD).
5. Run `python3 tools/validate.py`. Fix every error before committing.
6. Commit to `main` with a message like `Weekly update 2027-01-04: +3 org, +4 youth, -5 expired`
   and push. Then write a short summary for IDDA (what was added/removed, anything urgent this week).

## Item formats

### org (grants for organisations)
```json
{"id":"short-unique-id","c":["TR"],"x":["optional excluded country codes"],
 "type":"eu|intl|regional|national|embassy|bilateral|foundation",
 "title":"…","funder":"…","emoji":"🌍",
 "opens":"2027-01-10 (optional)","deadline":"2027-02-01T23:59:00+01:00 or empty string",
 "st":"upcoming|later|watch|rolling (only when deadline is empty)","badge":"short label, e.g. Next: spring 2027",
 "dlText":"explanation when there is no fixed deadline",
 "amount":"…","who":"…","req":["…","…"],"period":"…","themes":["climate","digital","youth","education","inclusion","democracy","rights","capacity"],
 "how":"…","tip":"one practical idea for IDDA","url":"https://official-page"}
```
`c` takes ISO country codes (`TR`, `EE`, …) or groups: `ALL`, `EU27`, `ERASMUS` (EU + IS LI NO MK RS TR GB CH),
`COE` (Council of Europe members), `NB8` (Nordic–Baltic), `ENL` (EU enlargement countries), `WB6`
(Western Balkans), `EEDC` (EU neighbourhood + Western Balkans + Türkiye), `EUROMED`, `DEV`
(all countries except high-income ones).

### youth
```json
{"id":"…","cat":"scholar|lead|startup|travel|train","title":"…","by":"…","emoji":"🎓",
 "opens":"optional","deadline":"ISO or empty","st":"…","badge":"…","dlText":"…","dlNote":"optional note",
 "get":"what you get","who":"who can apply","url":"https://official-page",
 "el":{"a":[18,30],"lv":["hs","ug","grad","pg","pro"],"nat":{"in":["…"],"x":["…"]},"n":"condition to double-check"}}
```
`el` drives the "Find programmes that fit you" tool: `a` = [min age, max age] (use null for no limit),
`lv` = allowed study levels (hs high school, ug university student, grad bachelor's graduate,
pg master's/PhD, pro working/youth worker), `nat.in` / `nat.x` = allowed / excluded citizenships,
`n` = a condition the visitor must check themselves. Leave out what you don't know.

## Rules
- Write in clear, simple English. No promises on IDDA's behalf.
- Never invent amounts, dates or eligibility. If unsure, leave the field general and add a `dlText`/`n` note.
- Dates: include the time zone offset from the official call; if no time is given use 23:59 local time.
- Keep at least the existing structure; never delete the file or empty a list.


# Part B – grants.json (Grants for organisations page: simple view)

The page (since 9 Dec 2026) has three tabs: **Open grants**, **Partner searches**, **Coming soon** (closed calls are hidden), a sort by deadline or newest added (each row shows its `added` date), and a Türkiye / Estonia / Both switch.
`grants.json` has `"v": 2` and three lists: `items` (grants), `ps` (partner searches), `platforms` (where we search), plus `na`.
Keep it short and useful. **Do not add** partnership leads, universities or organisations IDDA already works with, corporate sponsorship / in-kind programmes, memberships, networks, awards without money, or general "growth" items. Only real funding calls go into `items` (`sec` is always `"fund"`).

Eligibility per country:
- `el` + `trn` = class and explanation for a **Türkiye**-registered NGO (`no` = not accessible).
- `ee` = `{"el": class, "n": explanation}` for an **Estonia**-registered NGO.
- `c` / `elo` = other eligible countries/groups and their class (kept for completeness).
Classes: `direct` (can lead) · `partner` (consortium partner) · `cond` (say exactly which condition) · `route` · `no`.

## Each weekly run (Part B)
1. **Do not delete closed calls.** Items with a past `dl` are hidden automatically. Always set `added` to the day of the run for new grants and partner searches – the page shows it and marks items added in the last 7 days as New. For annual calls whose round has closed, set `st:"recurring"`, keep the old deadline in `lastdl`, remove `dl`, and describe the next round in `dlt`.
2. **Re-check** items with `st` = `upcoming`, `recurring` or `confirm` and items closing in ≤30 days on their official pages; set `dl` (and `opens` if the call opens later) when dates are published.
3. **Search for new grants**: official sources first (EU Funding & Tenders, Erasmus+/ESC/Horizon, EU Delegation Türkiye & siviltoplumsektoru.ab.gov.tr, Council of Europe Ankara, UN agencies in Türkiye, embassies in Ankara/Istanbul, Turkish ministries, development agencies, Turkish foundations; Estonia: KÜSK, Harno, ESTDEV, KIK, Kultuurkapital, Integration Foundation, EEA & Norway Grants, Nordic Council of Ministers, CERV, LIFE).
   Also use opportunity pages and social posts **to discover** calls: STGM hibe duyuruları, fundsforNGOs (Türkiye), DevelopmentAid, euagenda.eu, Turkish "hibe duyurusu" pages, LinkedIn and Instagram posts of funders and Turkish grant pages. Always verify on the official page and record where you found it in `via` (e.g. `"via":"STGM"`, `"via":"LinkedIn"`).
4. **Search for partner searches** (organisations looking for consortium partners, or wanting to join one) for Erasmus+ KA210/KA220 (all sectors), KA1 youth projects, Capacity Building (youth, VET, HE), Virtual Exchanges, European Youth Together, CERV, Creative Europe and Horizon Europe (Clusters 2, 5, 6, Missions):
   SALTO Otlas, EPALE partner search, European School Education Platform, b2match Horizon brokerage events, NCP partner-search pages (Net4Society, ISERD, GREENET, Horizon Europe NCP sites), the Funding & Tenders portal partner search, LinkedIn posts ("looking for partners" KA220 2027, "ortak arıyoruz Erasmus+"), Turkish pages.
   Add each to `ps`. Remove entries whose partner-request deadline (`pdl`) has passed by more than 2 weeks, or whose call has closed. Never invent contact details; link to the post.
5. Keep the **official publication date** in `pub`. `added` = first day on the page; `ver` = day you last checked.
6. Update `updated` to today. Run `python3 tools/validate_grants.py` (and `python3 tools/validate.py`). Fix all errors.
7. In the weekly summary, list: new grants (title, deadline, eligibility), new partner searches (organisation, programme, deadline), deadline changes, and calls closing in 14 days.

## Grant format (grants.json → items)
```json
{"id":"unique-id","sec":"fund",
 "typ":"direct|consortium|embassy|foundation|institutional",
 "t":"title","f":"funding organisation","fc":"ISO2 / EU / INT","cont":"EU|AS|AF|NA|SA|OC|GL","reg":["EU"],
 "th":["youth","climate","digital", "..."],
 "el":"direct|partner|cond|route|no","trn":"Türkiye assessment","ee":{"el":"direct|partner|cond|route|no","n":"Estonia assessment"},"c":["EU27"],"elo":"direct",
 "amt":"official amount text","amax":12345,"cof":"co-financing","dur":"duration",
 "pub":"YYYY-MM-DD","added":"YYYY-MM-DD","ver":"YYYY-MM-DD",
 "opens":"optional YYYY-MM-DD","dl":"ISO 8601 with offset, or omit","st":"rolling|ongoing|recurring|upcoming|confirm (when no dl)",
 "lastdl":"YYYY-MM-DD","dlt":"deadline text","desc":"short official description","req":["key requirements"],"how":"how to apply",
 "contact":"official contact","url":"official page","src":["official source URLs"],"via":"where we found it (optional)",
 "idea":"one-line project idea for IDDA (optional)","s":{"e":0,"r":0,"f":0,"p":0,"x":0,"g":0}}
```
Theme keys allowed by the validator: climate, env, energy, circular, green, edu, vet, he, youth, digital, ai, dskills, dinnov, socinn, inclusion, civic, democracy, rights, media, medialit, entre, startups, rnd, gender, women, intl, capacity, culture, sdg, health, rural, community.

## Partner-search format (grants.json → ps)
```json
{"id":"ps-unique","prog":"KA220-YOU / HORIZON-CL2-2027-01-DEMOCRACY-02 …","grp":"erasmus|cb|horizon|other",
 "k":"lead (coordinator looking for partners) | join (wants to join a consortium)",
 "org":"organisation","cc":"ISO2 country or empty","t":"project title / topic","seek":"what they are looking for",
 "pdl":"partner-request deadline YYYY-MM-DD or empty","cdl":"call deadline YYYY-MM-DD or empty",
 "posted":"YYYY-MM-DD or empty","proj":"project dates text or empty","via":"SALTO Otlas | EPALE | LinkedIn | b2match …",
 "url":"link to the post","added":"YYYY-MM-DD"}
```
