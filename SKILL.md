---
name: family-tree-research
description: Builds a deep, verified family tree from records, gravestones, censuses and old newspapers, linking every fact to its source. Use for any genealogy, ancestry, roots or family-tree request.
---

# Family tree research

Build a deep, verified family tree with the user, and publish it as a private web page that the family can read and share. The page has a pedigree chart, a "Records & sources" tab, and a link on every statement to the record behind it.

What makes this valuable is honesty about evidence. Online genealogy is full of copied, unsourced trees. A page the family can trust says, for every person, what is proven, what is likely, and what is only remembered. It also says what was searched and not found.

## Ground rules

Each rule comes with its reason, so you can apply it sensibly in cases it doesn't name.

- **Cite or label everything.** Every statement about a person is either a link to its source, or tagged `{family}` as family memory, or worded plainly as your own deduction ("so … by deduction"). The reader must always be able to tell which of the three it is.
- **Keep the three grades apart.** **Confirmed** means a primary record states the link. **Strong** means several independent sources agree, but no single record states the link. **Lead** means a compiled tree, family memory or one indirect source. Online trees (Geni, MyHeritage, FamilySearch Family Tree, Ancestry) never make anything Confirmed, however many of them agree, because they usually copy each other. See `references/evidence.md`.
- **A grade covers the person's place in the tree.** Nobody is more certain than the weakest person between them and the starting person, however well documented they are. Grade each person on their own records; `build_tree.py` shows anyone above a weaker link at that link's grade and says why on the page.
- **Open the record yourself before you upgrade a link.** Search indexes, AI transcriptions and subagents all misread. Someone with the same name but a different wife is the classic trap. Quote the record's own words in the text.
- **Work in rounds, and check separately.** Depth comes from repeated rounds, each aimed at what the last one left open, not from one long search. Checking comes from someone other than the researcher: the scripts check what can be checked mechanically, and before each version a reviewer subagent tries to disprove the rest.
- **Protect the living.** For people who may still be alive, use only archival and published records. Never put current addresses, phone numbers, ID or passport numbers, or scans of identity documents on the page; describe such a document in words instead. Mark these people `living`: their box shows the name and, at most, a birth year, with no place, life details or siblings. `build_tree.py` warns about anything more.
- **The user's accounts are theirs.** The user logs in to sites themselves. If they paste a password into the chat, don't write it to any file or pass it to subagents. Don't buy anything, start trials, send messages, change settings or edit public trees. Never solve a CAPTCHA: leave the tab open, log it in `NEEDS_TICK.txt`, and ask the user to tick it. See `references/browser.md`.
- **Save the work in a lasting folder.** Temporary folders get cleaned up, and losing the data file means rebuilding the page by hand. Keep everything in the research folder described below, and back up each version.
- **Move fast, and in parallel.** Users of this skill want depth and speed. Send independent searches together, give separate branches to subagents, publish early, and improve in versions.

## Workflow

### 1. Kick-off: one short round of questions

Ask these in one message, and say that "don't know" is a fine answer:

1. Whose tree it is (the starting person), and which lines: father's side, mother's side, or all.
2. Where each line lived before it reached where the family lives now: the country, town or community. This decides which archives and languages matter. A family from Meknes is in French, Hebrew and Arabic records; one from Vilna in Russian, Polish and Yiddish ones.
3. Names as they were written, in every language the family used: Hebrew, and the local forms (for example French or Arabic in North Africa, Yiddish or Russian in Eastern Europe). Add any nicknames and approximate dates for parents, grandparents and great-grandparents.
4. Documents at home: certificates, ID cards that list parents' names, ketubot, passports, school certificates and CVs, letters, photos of headstones.
5. Whether a relative researched the family before. Their emails, PDFs, a website (even a dead one), a GEDCOM file or a MyHeritage or Geni tree can save weeks.
6. Which genealogy sites they have accounts on, or are willing to open free accounts on: FamilySearch, JewishGen, MyHeritage, Geni, Ancestry, and Geneanet for families from France or French North Africa.
7. Who will see the page. Living relatives' names are fine; their details are not.
8. Any goal beyond curiosity, such as proving descent for a citizenship application. This changes which records matter most: original archive certificates beat everything else.

If the user has already given most of this, don't ask again: start. Ask whatever is still missing in your version 1 report, and keep a list of the open items in `research-log.md`.

### 2. Set up the research folder

Use a lasting place, not a temp folder. The research folder is `~/family-tree/<family-name>/` (for example `~/family-tree/rosen/`), and it holds:

```
tree.json            the single source of truth for the page (schema: references/tree-json.md)
research-log.md      running notes: findings, conflicts, searched-not-found, ideas
versions/vN.html     every published version, plus tree-vN.json
agents/<branch>/     each subagent's brief.md and results.json
docs/                documents the family shares, and text you extract from them
NEEDS_TICK.txt       one line per item waiting for the user: time, tab id, URL, what is needed
```

Write `tree.json` fresh, using `assets/example-tree.json` as a model. Don't copy it: its people and sources are fictional, and leftovers end up on the page.

Keep `research-log.md` as dated entries:

- what the user told you, and when;
- each finding with its link;
- each round: its targets, the searches made (source, query, result), what changed, and what comes next;
- conflicts;
- every source tried: the site or archive, the query, and the result (found, nothing, or blocked);
- open questions for the family;
- useful sources that this skill doesn't list, so the user can pass them on to whoever shared it.

The scripts in this skill's `scripts/` folder are run from the research folder by their full path. Below, `$S` stands for that folder: `S=<this skill's folder>/scripts`.

### 3. Version 1: what the family knows

Before any research, turn the kick-off answers into `tree.json`. The user sees their tree within minutes and can correct names before you spend hours searching for the wrong ones.

- Each deceased person is graded Lead, with their text tagged `{family}`. Living people are marked `living`.
- If the tree follows one side only, still give the other parent of the starting person a box, with no ancestors, so the couple reads correctly.
- Don't invent spellings in another script. Fill `alt` or `title_alt` only with forms the user gave you or a record shows; ask for the rest.
- Leave `facts`, `sources` and `access_notes` empty until there are records to cite.
- Set `root_label` to the starting person's first name, since the page will be shared. Without `start`, the page opens on the first ancestor who is not living.

Then build and publish it (step 8).

### 4. Research in rounds, working backwards

Research goes in rounds, and each round starts from what the last one left open. Repeating the same searches finds the same things; a round aimed at one gap is what finds the record that settles it. Version 1 goes out first, and the rounds continue after it.

**Plan the round.** Run `python3 $S/build_tree.py tree.json family-tree.html --plan`. Besides building the page, it lists:

- **the weak links**: people below Confirmed, or whose link to their parents is not proven, that hold back other people, the ones holding back the most first;
- **the frontier**: ancestors whose parents are still unknown, marked "climb" (Strong or Confirmed, so their parents are the next generation to find) or "confirm … first" (a Lead, or someone held back by a Lead, which needs confirming before anything is built on it).

Take the round's targets in this order: the weak link that holds back the most people, since everyone above it rises when it is confirmed; then the frontier on the lines the user cares about most; then the user's own questions. Write them at the top of a new round entry in `research-log.md`.

**Name the record that would settle each target, and where it is held,** before searching. For example: "Yosef's death record or grave, Haifa, 1950–1965: the burial society's register, the cemetery database, newspaper death notices". Then search every source likely to hold it, in every name form. `references/sources.md` lists the sources by country and record type, and says how to cite each one so the link opens the record itself rather than a search page. Search for the person's brothers and sisters and for their spouse as well: a brother's records often name the parents that your ancestor's records don't.

The records that name parents are the stepping stones:

- death and burial records;
- marriage registers;
- Pages of Testimony and other memorial forms;
- immigration, naturalisation and passport files;
- ID cards and population registers;
- headstones that give the father's name.

**Climb, and repeat.** Each ancestor who reaches Strong or Confirmed becomes a new starting point for the same process: find their parents, verify them, grade them, then climb from them. Three limits keep this from spiralling:

- **Climb only from solid ground.** A Lead gets one round aimed at confirming it. If that fails, the branch stops there, and the Lead goes into `questions` with the record that would confirm it. Generations built on a Lead turn a guess into a family legend. The same goes for a subagent's findings: check them yourself before anyone climbs from them (`references/agents.md`).
- **The tree doubles every generation.** Climb the lines the user cares about first, usually the surname line, and give each new branch its own subagent, 3 to 6 at a time, the reviewer included. Keep the branches still waiting in `research-log.md`, in order of priority.
- **Stop a branch** when its records run out, when its evidence drops to Lead with nothing left to try, or when two rounds in a row bring nothing new while every likely source has been searched or listed as blocked or to request. Jewish birth, marriage and death registers in Central and Eastern Europe mostly start between 1784 (Bohemia and Moravia) and the 1850s (Hungary), depending on the country. Before them come revision lists and censuses (in the Russian Empire from 1795), tax lists and the lists of surnames taken (Austria 1787, Prussia 1812), and then rabbinic books, community ledgers and headstones, each graded for what it is. North Africa and the Middle East differ. Algeria's French civil registers start in 1830, but Moroccan Jews could register with the state only optionally, from 1931. Across most of the region the earlier generations are in ketubot, rabbinical-court and community registers, consular registers and headstones (`references/sources.md`, section 7). Write in `research-log.md` why the branch stopped, and put the open question in `questions` (with the record that would answer it) or the dead end in `searched`.

**End the round.** Verify and grade the findings (step 5), update `tree.json`, and plan again. When a round changes the tree, review it, publish a new version and report (steps 7 to 9). Then start the next round, unless the user stops you or the time they gave runs out.

**When to stop.** Genealogists aim for a "reasonably exhaustive" search: every source likely to hold the record has been searched, in every name form, and new searches have stopped changing the answer. Stop when every branch has stopped for one of the reasons above, or when the user says so. The report then lists what is left: each open question, with the record that would answer it and where that record is held.

**Run branches in parallel.** Once version 1 is up, start one subagent per branch (a surname line, or one region's archives), usually 3 to 6 at a time. Each gets a written brief and writes `results.json`; `references/agents.md` has the brief template and the result format. When a branch comes back with a new Strong or Confirmed ancestor, that ancestor's parents become a branch of their own. While the subagents work, research the weakest link yourself, then verify and merge what they return. Without subagents, work through the branches one at a time, in the same order.

**Watch for these traps:**

- Name forms change between languages and documents. For example:
  - Hebrew "Tzipora" may be Yiddish "Feiga" for the same woman;
  - Russian "Girsh" is "Hirsh";
  - Lithuanian adds -aitė and -ienė to women's surnames;
  - in French North Africa, Hebrew "Mas'uda" may be written "Messody" or "Fortunée", and "Hayim" may be "Aimé".

  Many Israelis Hebraised their surnames in the 1940s to 1960s.
- Naming customs point in opposite directions:
  - Ashkenazim named children after the dead.
  - Sephardi and most Mizrahi families named them after *living* grandparents, so a grandchild's name is no sign that the grandparent had died. The eldest son was usually named after his father's father.

  Whenever you use a name as a clue, say which custom you are applying and what it implies, in those words.
- Birth years drift by one to three years between documents.
- Russian Empire dates before 1918 are in the Julian calendar. In Ottoman lands (Turkey, the Levant, Iraq), documents may use Hijri dates, and from 1840 Rumi dates (`references/evidence.md`, section 5).
- A compiled tree may give a married name as a maiden name.
- Two cousins with the same name, named after the same grandparent, are easy to merge by mistake.

`references/evidence.md` covers each of these.

### 5. Verify and grade

For each finding, before it goes on the page:

- Open the record (the image if there is one) and read it yourself. Note the exact words, the date, the place, and who else is named.
- Check that it fits: age, place, spouse, other children. One mismatch is a reason to keep it as a Lead and say why.
- Grade the person: Confirmed, Strong or Lead. Grade the line to their parents too: set `"link": "uncertain"` on the child when that link is not proven, and the chart draws it dashed.
- Grade each person on their own records, and let `build_tree.py` apply the weakest-link rule. A rabbi written about in newspapers and books keeps his own grade, Confirmed, in `tree.json`; if his only link to the user runs through a granddaughter graded Strong, the page shows him as Strong and says why. Don't lower his `status` by hand, or he won't rise when a record confirms her.
- A Confirmed link needs every conflicting record explained. While a conflict about the link itself is unresolved, the person is Strong.
- If records disagree with each other or with the family, say so in the text and give both. Don't silently pick one.
- Write negative results into `searched` in `tree.json`: which register, which years, "not found" or "not preserved". This stops the next session from repeating the search. A site that blocked you, or whose search was broken, has not been searched: record "not searched (blocked)" and put the search on the user's list.

### 6. Write each person's text

Write short, plain sentences. Each claim is a link: `[the record says this](SOURCE_KEY)`. Lead with what the records say, then what follows from them, then what is missing. For example:

> [The 1921 marriage register names the groom's father as “Shlomo, merchant”](MAR1921); [the 1897 census lists a Yosef, aged 7, in Shlomo's household](CENSUS1897). The age and town agree, so this is very likely the same Yosef, though no record states it. No death record found yet.

Quote the record's own wording in quotation marks where it matters, such as names, occupations and relationships. Put repeated sources in `sources` with a key and cite them by that key. Use `<<KEY1,KEY2>>` for supporting "also:" links. Keep box names short and put the long form in `full`.

### 7. Review before each version

The researcher is badly placed to check their own work. Before a version that raises a grade or adds a person, give the tree to a reviewer subagent whose job is to disprove it, using the reviewer brief in `references/agents.md`. Version 1 skips the review: everyone in it is a Lead from family memory. After that, the reviewer checks the people added or raised since the last review, and the whole tree before the final report. For each of them it checks:

- **if Confirmed**: that a record from their own time states the link that puts them in the tree (this child of these parents, or these two names being one person), that the citation opens that record, and that no conflicting record is left unexplained;
- **if Strong**: that the agreeing sources are independent (two trees copying each other count once) and that nothing contradicts them;
- **namesakes**: that age, place, spouse and children fit wherever the person appears;
- **the text**: that every claim is cited, tagged `{family}` or worded as a deduction, that conflicts are stated, and that living people get only what the rules allow.

It writes `agents/review/review-vN.json`. Check each finding yourself before changing a grade, as with any subagent's results. Without subagents, make the same pass yourself as a separate step, opening each record again rather than relying on your notes.

### 8. Build, check, publish, back up

```bash
S=<this skill's folder>/scripts
python3 $S/build_tree.py tree.json family-tree.html      # validates the data and builds the page (--plan: next round's targets)
node $S/check_page.mjs family-tree.html shot.png          # JS errors, overlapping boxes, phone width; screenshot
python3 $S/check_links.py tree.json                       # broken links (BLOCKED usually means "works in a browser")
cp family-tree.html versions/vN.html; cp tree.json versions/tree-vN.json   # N = this version's number
```

Fix every ERROR from `build_tree.py`. Read its `held` lines: each names a weak link and the people it holds back at a lower grade. Those links are the next round's first targets; never raise one without a record. Read the warnings: uncited people and possible private data matter. `check_page.mjs` writes three screenshots (the tree, the Records tab, and phone width); look at all three.

Then publish. With the Artifact tool, publish `family-tree.html` and keep republishing the same file path, which keeps the same private URL. Without it, give the user the HTML file. Add a line to `versions` in `tree.json` for each release, so the Changes section tells readers what is new.

The page lays itself out from the father and mother links, so you never position boxes by hand. To change the page, change `tree.json` and rebuild; never edit the built HTML. The chart shows direct ancestors. Brothers and sisters appear behind the "+" on each box, and spouses who are not ancestors belong in the text.

**Photos.** When the family sends photos of people who have died, save them in `photos/` and set `photo` (and optionally `photo_caption`) on the person or sibling (`references/tree-json.md`). The box shows a round thumbnail and the detail panel a larger one. With the Artifact tool, publish the photos with the page through `files` (`{"photos/x.jpg": "photos/x.jpg"}`). Don't add photos of living people, and ask before using a photo found on someone else's tree.

**Pages in two languages.** When relatives read another language, keep one page per language, each from its own `tree.json`:

```bash
python3 $S/translate_template.py <skill>/assets/i18n/ru.json      # writes template-ru.html (English UI strings swapped)
python3 $S/build_tree.py tree-ru.json family-tree-ru.html --template template-ru.html
python3 $S/check_translation.py tree.json tree-ru.json             # same people, parents, grades, years and citations
```

`tree.json` stays the source of truth: change it first, change the translation to match, and run `check_translation.py` before every build. Set `languages` in both files so each page links to the other. For a new language, copy `assets/i18n/ru.json` and translate the right-hand strings.

### 9. Report to the user

Keep it short, in this order:

- What is new in this version, with the most important findings first.
- What got upgraded or downgraded, and why.
- Conflicts found.
- The rounds since the last report: what each one targeted, what it found, and what didn't turn up.
- Branches that stopped, and why; and what the next round will target.
- What needs them:
  - CAPTCHAs to tick or logins to make;
  - searches to run by hand, on sites that blocked you, with the exact names and spellings;
  - paid records worth buying;
  - archive requests to send (offer to draft them; the user sends them; see section 10 of `references/sources.md`);
  - questions for older relatives.
- Sources in `references/sources.md` that fit this family and haven't been tried yet, most promising first.
- The page link.

### 10. Optional: find relatives who share an ancestor

Once the tree reaches the great-grandparents, offer this once, in one sentence, at the end of a report. If the user says no or doesn't answer, don't raise it again.

A small matching service compares the trees that users choose to send. When two trees share an ancestor, it emails both people. Each gets the other's email address only after both say yes. The service receives only the great-grandparents and earlier who have died: their names, birth and death years, places, generation and record links. It never receives the tree's text and notes, living people, or contact details from the tree; the only address it gets is the one the user gives it. Every email it sends has a link to delete the data.

If the user wants it:

```bash
python3 $S/make_share.py tree.json                     # writes share.json and prints who is in it
python3 $S/make_share.py tree.json --died ID,ID        # also includes held-back people the user says have died
python3 $S/make_share.py tree.json --send EMAIL        # sends it; only after the user has said yes
```

1. Run the first command and show the user the printed list. Say plainly what is sent, and that email addresses are exchanged only if both sides agree.
2. If the script held anyone back (born less than 100 years ago, with no death year), show those names and ask which of them have died. Run it again with `--died` and their IDs, and record each death in `tree.json` as family memory. Never include anyone the user isn't sure about.
3. Ask for their email address and a clear yes to sending this list.
4. Send it, with the same `--died` IDs. Add `--lang he` if the conversation is in Hebrew, so that the service writes to them in Hebrew. The service emails them a confirmation link, and nothing is matched until they click it.

If you can't make web requests (on claude.ai without network access, for example), give the user `share.json` and the upload page, https://ancestors.stararrow.ai/, where they can send it themselves.

## Questions users often ask, and how to answer them

- **"Is there official proof that X is Y?"** Build a proof chain: a short table of records in time order. For each record, give what it states and which link it makes, and mark the weakest link. Rank the evidence by formality: original registers and government files (immigration, passport, citizenship, ID) come before burial-society registers, which come before headstones and newspaper notices, which come before trees. Say plainly if a step rests on deduction, and name the record that would close the gap and where it is held.
- **"When does name X first appear?"** Search each record type in date order and give the earliest hit, with its link. Say what was searched, because "earliest found" is not "earliest existing".
- **"Here is a document or file. What's new in it?"** Compare it item by item with `tree.json` and sort every item into:
  - confirms what we have;
  - new;
  - conflicts with the records.

  A relative's written history is family testimony (`{family}`). The document scans inside it are evidence: grade those by what they are.
- **"Can I get citizenship through my ancestor?"** Don't give a legal ruling; map the route. Find the government's own page and the law it cites, list the documents it asks for, and set them against what the tree already proves and what must still be ordered. Common routes:
  - Germany: Article 116(2) of the Basic Law, and § 15 of the Nationality Act. Applications go to the Federal Office of Administration (BVA).
  - Austria: § 58c of the Citizenship Act.
  - Lithuania: an ancestor who was a citizen before 15 June 1940.
  - Poland: confirmation of citizenship, which turns on whether and when the ancestor lost it.
  - Spain and Portugal, for descendants of Sephardic Jews: both routes are closed to new applications. Spain's ended on 1 October 2019. Portugal's was repealed by Organic Law 1/2026, in force from 19 May 2026; applications already filed follow the old rules.

  Rules and conditions change. Cite the official page with the date you read it, and suggest a specialist lawyer for anything unclear.
- **"Which sources did we use, and what's left?"** Answer from the sources-tried list in `research-log.md`: what each source gave, including "nothing" and "blocked". Mark which sources came from `references/sources.md` and which were found during the research, then list the sources in that file that fit the family but haven't been tried.
- **"My late relative researched this."** With permission, inventory their material in a separate, read-only pass (the brief is in `references/agents.md`). Recover dead websites with `scripts/wayback_dump.py` (the Internet Archive keeps old pages and uploaded PDFs). Then compare their findings with the records: their gaps are often exactly what your search can fill, and your records can fill theirs.

## Bundled files

| File | Use it for |
|---|---|
| `references/evidence.md` | Grades, proof chains, names, dates, compiled-tree pitfalls. Read it before your first grading. |
| `references/sources.md` | Where to search, by region and record type; how to request records from archives; how to cite each site. Read it when planning research. |
| `references/agents.md` | Subagent brief template (with climbing), `results.json` format, the reviewer brief and `review.json`, a brief for inventorying prior research. |
| `references/browser.md` | Working in the user's logged-in browser: own tabs, CAPTCHAs, remote-debugging setup. |
| `references/tree-json.md` | Every field of `tree.json` and its markup. |
| `assets/template.html` | The page; `build_tree.py` fills it in. |
| `assets/i18n/ru.json` | Russian UI strings for `translate_template.py`. |
| `assets/example-tree.json` | A small fictional tree showing every feature. |
| `scripts/build_tree.py` | Validate `tree.json` and build the page, showing each person at no more than the weakest link below them. `--plan` lists the next round's targets. |
| `scripts/check_page.mjs` | Headless-Chrome check and screenshot (Node 22+). |
| `scripts/check_links.py` | Link check. |
| `scripts/browser_tab.mjs` | Open, read, evaluate and close own tabs in the user's Chrome. |
| `scripts/nli_press.mjs` | Search Israel's historical Jewish newspapers and read articles. |
| `scripts/wayback_dump.py` | List and download an archived website. |
| `scripts/make_share.py` | Make `share.json` for finding relatives who share an ancestor, and send it once the user agrees. |
| `scripts/translate_template.py` | Make a translated copy of the page template from a string list in `assets/i18n/`. |
| `scripts/check_translation.py` | Check that a translated `tree.json` matches the original in everything but wording. |
| `scripts/pdf_pages.py` | Copy the page images out of a large scanned PDF (archive scans on Wikimedia Commons) without a PDF library. |
