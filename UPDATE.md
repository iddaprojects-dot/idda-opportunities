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


# Part B – grants.json (Global Funding & Partnership Intelligence hub)

The hub is curated for IDDA's NGOs **registered in Türkiye and in Estonia**; visitors can also pick any other country.
Eligibility is the most important field and is stored per country:
- `el` + `trn` = class and explanation for a **Türkiye**-registered NGO (`no` = not accessible).
- `ee` = `{"el": class, "n": explanation}` for an **Estonia**-registered NGO.
- `c` = countries/groups whose NGOs can take part, with `elo` = their class; optional `cp` = partner-region groups (class "partner").
  Groups: `ALL`, `EU27`, `ERASMUS` (EU + IS LI NO MK RS TR GB CH), `ESC` (EU + IS LI MK TR), `HORIZON` (EU + associated countries), `DEPL` (Digital Europe), `ENL` (enlargement), `COSTM`, `BSB`, `COE`, `NB8`, `ALFM`, `WB6`, `EEDC`, `NE`, `NS`, `CA`, `SSA`, `LATAM`, `ASIA`, `PAC`, `DEV` (non-high-income) – or ISO country codes.

## Each weekly run (Part B)
1. **Do not delete closed calls.** The page moves items with a past `dl` to the Archive automatically. For annual calls whose round has closed, set `st:"recurring"`, keep the old deadline in `lastdl`, remove `dl`, and describe the expected next round in `dlt`.
2. **Re-check** items with `st` = `upcoming`, `recurring` or `confirm` and items closing in ≤30 days on their official pages; set `dl` when a fixed deadline is published; record extensions.
3. **Search for new calls** (official sources only; aggregators only to discover): Türkiye and **Estonia** first (Estonia: KÜSK, Harno, ESTDEV, KIK, Kultuurkapital, Integration Foundation, RTK/ministries, EEA & Norway Grants, Nordic Council of Ministers, CERV, LIFE) (EU Delegation & siviltoplumsektoru.ab.gov.tr, Council of Europe Ankara, UNDP/UN Women/UNFPA Türkiye, embassies in Ankara/Istanbul, ministries, development agencies, TÜBİTAK, Turkish foundations, STGM), then EU programmes open to Türkiye (Erasmus+, ESC, Horizon Europe, Digital Europe, Interreg NEXT), then global foundations, UN funds, corporate programmes, awards, networks. Search in English and Turkish (and German/French for embassy schemes). Cover all continents over time.
4. **Verify eligibility for a Türkiye-registered NGO (`el`) and an Estonia-registered NGO (`ee`)** against the official guidelines, and set `c`/`elo` for other countries. Classes:
   `direct` (IDDA can lead) · `partner` (consortium partner) · `cond` (conditions/confirmation needed – say exactly which) · `route` (sponsorship/partnership, not a grant).
   Use `no` when that country's NGO cannot take part (the page lists it under "Checked – not accessible"). If no country is relevant, add a short entry to `na` instead.
5. Keep the **official publication date** in `pub` (never use the day you found it). `added` = first day in the hub; `ver` = day you last checked.
6. Update `updated` to today. Run `python3 tools/validate_grants.py` (and `python3 tools/validate.py`). Fix all errors.
7. In the weekly summary, list: new items (title, deadline, eligibility), deadline changes, items closing in 14 days, and newly archived items.

## Item format (grants.json → items)
```json
{"id":"unique-id","sec":"fund|partner|corp|grow",
 "typ":"direct|consortium|embassy|corporate|foundation|award|institutional|tech|network|membership|probono|representation",
 "t":"title","f":"funding organisation","fc":"ISO2 of funder country, or EU, or INT",
 "cont":"EU|AS|AF|NA|SA|OC|GL (funder's continent; GL = global/UN)","reg":["continents where partners/activities can be"],
 "th":["climate","env","energy","circular","green","edu","vet","he","youth","digital","ai","dskills","dinnov","socinn","inclusion","civic","democracy","rights","media","medialit","entre","startups","rnd","gender","women","intl","capacity","culture","sdg","health","rural","community"],
 "el":"direct|partner|cond|route|no","trn":"Türkiye assessment","ee":{"el":"direct|partner|cond|route|no","n":"Estonia assessment"},"c":["EU27"],"elo":"direct","cp":["SSA"],
 "coord":"Yes|No|?","prt":"Yes|No|?",
 "amt":"official amount text","amax":12345,"cof":"co-financing","dur":"duration",
 "pub":"YYYY-MM-DD","added":"YYYY-MM-DD","ver":"YYYY-MM-DD",
 "opens":"optional ISO","dl":"ISO 8601 with offset, or omit","st":"rolling|ongoing|recurring|upcoming|confirm (when no dl)",
 "lastdl":"YYYY-MM-DD (recurring)","dlt":"deadline / next-round explanation",
 "desc":"official description (short)","req":["key requirements"],"how":"how to apply","contact":"official contact",
 "url":"official page","portal":"optional application portal","src":["official source URLs used"],
 "idea":"IDDA project idea (our recommendation)","partners":"suggested partners","strat":"next action","diff":"Low|Medium|High",
 "s":{"e":0,"r":0,"f":0,"p":0,"x":0,"g":0}}
```
`s` = sub-scores 0–10: e eligibility (direct 10, partner 8, cond 4–7, route 5), r relevance to IDDA, f funding potential, p strategic partnership value, x feasibility, g geographical relevance. The page adds the "time before deadline" score and computes the weighted total (25/20/15/15/10/5/10).
`amax` is an approximate maximum in EUR, only for sorting; use null if unknown. Write "Not specified" rather than guessing.
