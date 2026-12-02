# Family tree research

A skill for Claude and Codex that builds a deep, verified family tree with you. It asks a few questions about your family, then searches censuses, Jewish community records, gravestones, archives and old newspapers, from Eastern Europe to North Africa and the Middle East. It builds the tree one generation at a time and links every fact to the record it comes from. Confirmed facts are kept apart from leads and family stories.

Most of the time it works on its own. When a site shows an "I'm not a robot" check, it brings that window to the front and asks you to click.

> **This is a fork** of [tomerbod/family-tree-research](https://github.com/tomerbod/family-tree-research). It adds photos, a phone-friendly person list, pages in two languages, and sources for the former Soviet Union. See [CHANGELOG.md](CHANGELOG.md). The zip link below is for the original; to use this fork, clone it instead.

**[Download the skill (zip)](https://github.com/tomerbod/family-tree-research/releases/latest/download/family-tree-research.zip)**

## Install

**claude.ai (web or desktop app)**
1. Download the zip above. Don't unzip it.
2. Go to **Customize → Skills**, click **+**, then **Upload a skill**, and choose the zip.
3. Code execution must be on (**Settings → Capabilities**).

**Claude Code**
```bash
git clone https://github.com/davidb1/family-tree-research ~/.claude/skills/family-tree-research
```

**Codex (CLI or IDE extension)**
```bash
git clone https://github.com/davidb1/family-tree-research ~/.agents/skills/family-tree-research
```

**Or just ask your model:** "Install the skill from https://github.com/davidb1/family-tree-research".

It works best where it can run scripts and open a browser (Claude Code, Codex).

## Use

Just ask, for example:

> Build my family tree on my father's side. My father is David Cohen, born in Haifa in 1960; his father was Moshe Cohen.

It works in rounds. You get a first tree within minutes. Each round then goes after the weakest link or the next generation up, and before each new version a separate reviewer tries to disprove every person marked Confirmed or Strong.

## Finding relatives (optional)

At the end, the skill can offer to send your tree's ancestors to [Shared Ancestors](https://ancestors.stararrow.ai), a small matching service. When someone else's tree shares an ancestor with yours, you both get an email, and email addresses are exchanged only if both of you agree.

Only great-grandparents and earlier who have died are sent: names, years, places and record links. Never living people, notes or contact details. Every email has a link to delete your data.

## Privacy

For people who may still be alive, the skill uses only archival and published records, and never puts addresses, phone numbers, ID numbers or identity documents on the tree page. The tree page is private until you choose to share it, and nothing is sent anywhere else unless you agree to the matching step.

## בעברית בקצרה

סקיל ל-Claude ול-Codex שבונה איתכם עץ משפחה מאומת: מפקדי אוכלוסין, רישומי קהילות, מצבות, ארכיונים ועיתונים ישנים, ממזרח אירופה ועד צפון אפריקה והמזרח התיכון, עם קישור למקור לכל פרט.
להתקנה ב-claude.ai: מורידים את ה-zip שלמעלה, ונכנסים ל-Customize ← Skills ← + ← Upload a skill. ב-Claude Code וב-Codex: פקודות ה-git clone שלמעלה. אפשר גם פשוט לבקש מהמודל להתקין את הסקיל מהקישור לעמוד הזה.

[Changes](CHANGELOG.md)
