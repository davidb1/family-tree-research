# tree.json: the page's data

`build_tree.py` turns `tree.json` into the page. `assets/example-tree.json` uses every field below.

## Top level

| Field | Required | Meaning |
|---|---|---|
| `title` | yes | Page title, 2–4 words ("The Levin Family"). |
| `title_alt` | | The title in a second script, shown above it. |
| `subtitle` | | The small line above the title ("Paternal line of …, research of May 2026"). |
| `intro` | | One or two sentences under the title. Markup allowed. |
| `root` | yes | The id of the starting person, drawn at the bottom. |
| `root_label` | | Label for generation 1. Use the person's first name: the page is shared, so "You" reads wrong to relatives. Default: "Start". |
| `gen_labels` | | Override any generation label: `{"5": "2× great-grandparents"}`. |
| `highlight` | | `"paternal"` (default), `"maternal"` or `"none"`: which line is drawn thick. |
| `highlight_label` | | The legend text for that line ("Levin surname line"). |
| `start` | | The id of the person selected when the page opens. Default: the first ancestor up the line who is not living. |
| `facts` | | Up to four headline facts: `[{"big": "7 generations", "text": "back to …"}]`. |
| `access_notes` | | Sentences added to the legend ("FamilySearch links need a free account."). |
| `sources` | | `{KEY: {url, title, kind, access}}`. See "Sources" below. |
| `people` | yes | `{id: person}`. See "People" below. |
| `questions` | | `[{"q": "…", "detail": "…"}]`: open questions, and the record that would answer each. |
| `searched` | | `[{"what": "…", "result": "…"}]`: searches already made without result. |
| `versions` | | `[{"v": 3, "date": "…", "notes": "…"}]`: the change log, shown newest first. |
| `footer` | | The footer line. |
| `languages` | | A switch to other language versions of the page: `[{"label": "English"}, {"label": "Русский", "href": "ru.html", "lang": "ru"}]`. The entry without `href` is the current page. The selected person carries over. |

## People

| Field | Meaning |
|---|---|
| `name` | Box label. Keep it short (about 20 characters). |
| `full` | The full name for the detail panel ("Yosef son of Shlomo Levin"). |
| `alt` | The name in another script or language. |
| `years` | The box's years line ("c.1850–1912"). |
| `place` | The box's place line ("Odessa → Haifa"). |
| `when` | The detail panel's life line ("born 3 Mar 1922, Town X; died 1990"). |
| `status` | `ok` (Confirmed), `strong` or `lead`: the grade of the person's own records. Leave it out for living people. The page shows the lower of this and the weakest link below them, with a line saying why. |
| `father`, `mother` | Ids of the parents. They drive the whole layout, so never position boxes by hand. |
| `link` | `"uncertain"`: the link from this person up to their parents is not proven, and is drawn dashed. Everyone above it is shown at Strong at most. When only one parent's link is unproven, grade that parent by it instead (the mother Strong, say) and explain in their text. |
| `living` | `true`: dashed box, with no place and no siblings. Give a living person only `name`, an optional birth `years`, parents, and a one-line `text`. |
| `rel` | Override the computed relationship ("Great-grandmother"). |
| `text` | What is known, with markup (below). |
| `siblings` | `[{"name", "years", "text", "photo", "half": true, "possible": true}]`, shown behind the "+" button. |
| `siblings_note` | A note under the siblings list, or the text shown when there are none. |
| `photo` | A photo of a person who has died: a path next to the page (`photos/sara.jpg`) or a URL. Drawn as a round thumbnail in the box and larger in the detail panel. Siblings take `photo` too. |
| `photo_caption` | A line under the photo, with markup: who took it, when, and where it comes from. |

## Names and dates

- **Box `name`**: the name the person used, with the surname. Use a woman's maiden surname when known ("Tova Weiss"), and put the married form in `full` ("Tova Rosen, née Weiss"). If only a first name is known, use it alone ("Feiga").
- **Unknown or approximate years**: "c.1890", "1890?" or "c.1850–?". For Holocaust victims, use the year if known, or "–1941/44".
- **Places**: the name used at the time ("Wilno"), with the modern name in `text` if it differs ("now Vilnius, Lithuania").

## Who is drawn

Only ancestors of `root` are drawn. A person who appears twice through cousin marriage is an error: keep one placement, and explain the other in `text`. Spouses who are not ancestors (second wives, for example) belong in `text` or `siblings_note`.

## Sources

```json
"MAR1921": {"url": "https://…", "title": "Town X Jewish marriages 1921, no. 14 (image)",
            "kind": "Civil and religious registers", "access": "free account"}
```

Keys use letters, digits and `_`. `kind` groups the Sources section; good groups are:

- Civil and religious registers
- Government files
- Censuses
- Burial registers and graves
- Newspapers
- Testimony
- Books
- Compiled trees (leads only)

## Markup in text fields

| Write | Shows |
|---|---|
| `[statement](KEY)` or `[statement](https://…)` | The statement, as a link to its record. |
| `<<KEY1,KEY2>>` | "(also: title · title)", supporting links. |
| `{family}` | A "per family" chip: family memory that no record states. |
| a newline (`\n`) | A line break. |

Hebrew and Arabic runs are isolated automatically, so mixed-direction text displays correctly.
