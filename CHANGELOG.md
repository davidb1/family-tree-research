# Changes

## 02.12.2026 (fork)
Improvements from using the skill on two families from the former Soviet Union.
- Page: photos of people who have died (`photo`, `photo_caption`), as a round thumbnail in the box, a larger one in the detail panel, and next to siblings.
- Page on phones: every person as a large button, generation by generation, above the chart; sticky tabs; the chart scrolls in its own box.
- Chart: fits the width of the box (but never so small that names can't be read), generation labels that stay on the left while the chart scrolls, and names that shrink to fit their box.
- Pages in two languages: `languages` in `tree.json` adds a switch between versions, and keeps the selected person. `scripts/translate_template.py` makes a translated template from a string list (`assets/i18n/ru.json`, Russian). `scripts/check_translation.py` checks that the two `tree.json` files match in people, parents, grades, years and citations.
- `scripts/pdf_pages.py`: copy single pages out of large scanned archive PDFs (for example on Wikimedia Commons) without a PDF library.
- Sources: the Soviet period (WWII award and loss records, and how a 1985 award rules out namesakes; ZAGS records; graves), the town of registration, Bessarabia, Wikimedia Commons archive files, and Rabbinate files for immigrants from the former Soviet Union.
- Browser tips: JewishGen's "List records" buttons, narrow searches, MyHeritage search URLs, BillionGraves thumbnails, and output that browser tools hide.

## 21.11.2026
Families from North Africa and the Middle East, after a reader pointed out that the skill assumed Eastern European roots.
- The first questions ask where each line lived before anything else, and ask for names in the languages the family actually used (French or Arabic as well as Yiddish or Russian).
- New sources section, "North Africa and the Middle East, and France" (`references/sources.md`, section 7): Algeria (the Crémieux decree, ANOM's online civil registers, the SCEC in Nantes, Mémoire des hommes), Tunisia (Grana and Twansa, Livorno), Morocco (why state registers are thin, SephardicGen's Moroccan databases, yahasra.org burials, the CAHJP's community records), Libya, Egypt, Iraq (the Iraqi Jewish Archive, the Babylonian Jewry Heritage Center), Syria, Yemen, Iran, the Ottoman lands, and France. Also SephardicGen, the CAHJP, the AIU and Geneanet; the free Israel immigration lists 1919-1974 and the Central Zionist Archives' immigration records, which help every family that arrived after 1919.
- Names: French civil forms of Hebrew names (Aimé for Hayim, Messody or Fortunée for Mas'uda, Mardochée for Mordechai), French spellings of Hebrew and Arabic names, and Sephardi surnames.
- Naming customs: Sephardi and most Mizrahi families named children after *living* grandparents, so a grandchild's name is no sign of a death. The old text gave only the Ashkenazi rule, which pointed the other way.
- Dates: Hijri and Rumi (Ottoman) calendars, with a converter.
- When a branch stops: where registers start in North Africa and the Middle East.
- Citizenship: Spain's and Portugal's routes for descendants of Sephardic Jews are closed to new applications (Spain since 2019, Portugal since 19 May 2026).
- Archive requests: name forms for each region; French archives are written to in French.
- Tested before release: the same seven test families (Moroccan, Algerian, Iraqi, Tunisian-Polish, unknown origin, a Sephardi citizenship question, and a Lithuanian family to catch regressions), run with the old and new versions on two models and graded blind.

## 16.11.2026
- Research now goes in rounds. Each round starts with `build_tree.py --plan`, which lists the weak links that hold back the most people and the frontier of ancestors whose parents are unknown; the round names the record that would settle each target, searches every source likely to hold it, and plans again.
- Climbing: each ancestor who reaches Strong or Confirmed becomes a new starting point. Leads get one confirming round before anything is built on them; branches stop when records run out, the evidence drops to Lead, or two rounds bring nothing new while every likely source has been searched or listed as blocked or to request.
- New rule: nobody is more certain than the weakest link between them and the starting person, and an unproven link holds everyone above it at Strong. `tree.json` keeps each person's own grade; `build_tree.py` shows anyone above a weaker link at that link's grade, adds a line saying why, and prints a `held` line per weak link. Existing trees build as before; some people may now show at a lower grade, and they rise again when the link below them is confirmed.
- Confirmed now also requires that conflicting records about the link are explained.
- A review before each version: a separate subagent tries to disprove every Confirmed and Strong person (reviewer brief and `review.json` in `references/agents.md`).
- "When the search is enough": the reasonably exhaustive search of the Genealogical Proof Standard (`references/evidence.md`, section 8).

## 12.11.2026
- Shorter description (under 200 characters), so the skill can be uploaded to claude.ai.
- New optional last step: find relatives who share an ancestor. `scripts/make_share.py` writes `share.json` (great-grandparents and earlier who have died: names, years, places, record links) and shows who is in it; once the user agrees, it sends the file to a small matching service. Email addresses are exchanged only after both sides say yes.
- Without network access, the user can send `share.json` themselves from the upload page.
- People born less than 100 years ago with no death year are held back; the skill asks the user which of them have died and includes only those (`--died`).
- `--lang he` (when the conversation is in Hebrew) makes the matching service's emails and pages Hebrew; the upload page has an English / Hebrew switch.

## 28.10.2026
- New sources: IGRA's All Israel Database; kibbutz and moshav archives; Tel Aviv burial society; JDC Archives names index; Genealogy Indexer; Yad Vashem deportations database.
- Germany expanded: address books, residence registers, restitution and currency-office files (Arcinsys, Archivportal-D), Mapping the Lives, Compact Memory, the 1938 Polenaktion. Austria: IKG Wien and Lehmann's address books.
- How to write archive requests (`references/sources.md`, now section 10).
- "Blocked" is no longer counted as "not found": blocked searches go on the user's list to run by hand.
- A log of every source tried; reports list relevant sources not yet tried.
- New common questions: citizenship by descent, and "which sources did we use?".

## First shared version
- Workflow, evidence grades, sources by country, page template and scripts.
