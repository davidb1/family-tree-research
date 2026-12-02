# Working in the user's browser

Many genealogy sites need a login, block plain scripts, or show bot checks. The way through is the user's own browser, logged in by the user, with you working in tabs you open yourself.

## Pick the browser tool

1. **A browser tool built into your environment**, such as Claude in Chrome or the desktop app's built-in browser. Use it if you have one: it is the simplest, and the user can watch.
2. **Chrome with remote debugging**, driven by `scripts/browser_tab.mjs` and `scripts/nli_press.mjs`. Use this for scripted searches and for subagents working in parallel, since each one opens its own tabs.

To set up option 2, ask the user to start a separate Chrome profile with a debugging port, then log in to the genealogy sites in that window:

```bash
# macOS
open -na "Google Chrome" --args --remote-debugging-port=9222 --user-data-dir="$HOME/.chrome-genealogy"
# Linux
google-chrome --remote-debugging-port=9222 --user-data-dir="$HOME/.chrome-genealogy" &
# Windows (PowerShell)
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="$env:USERPROFILE\chrome-genealogy"
```

Recent Chrome versions refuse a debugging port on the everyday profile, which is why a separate `--user-data-dir` is used. Logins there persist between sessions.

Tell the user, once, that while this window runs, programs on their computer can control it. They should use it only for genealogy sites and close it when the research is done. If they pick a port other than 9222, set `CDP_PORT`.

Check that it works: `node scripts/browser_tab.mjs list`.

## Rules, and why

- **Your own tabs only.** Open a new tab for each task and close it afterwards. The user's tabs may hold their email or bank.
- **The user logs in.** Never type a password. If one appears in the chat, don't write it to files, briefs or logs. The user can change it later; your files may last longer than they expect.
- **CAPTCHAs and bot checks are for the human.** Don't solve, bypass or farm them out. `browser_tab.mjs read` detects common ones and logs the tab to `NEEDS_TICK.txt`. Tell the user which tabs need a tick, keep working on other sources, and come back afterwards.
- **Blocked is not "not found".** Some sites refuse scripted browsers or extensions, and some search forms are simply broken. Don't count those as searched. Log each one in `NEEDS_TICK.txt` with the exact query (names in every spelling, years, place), so the user can run it by hand, and record "not searched (blocked)" in `searched` until they do.
- **No side effects.** No purchases, trials, messages to other members, tree edits, profile changes or "add to my tree" clicks. Ask the user if a record is paywalled or needs a message to a tree owner.
- **Be gentle.** Run one query at a time per site, and keep a few subagents rather than many. Geni and Google Books in particular start showing CAPTCHAs after bursts of searches.

## Useful techniques

- **Use the site's own data endpoints from inside the tab.** Many sites load search results as JSON or XML. Running `fetch()` inside your tab with `browser_tab.mjs eval` sends the user's cookies and passes the bot check. `nli_press.mjs` does this for the National Library of Israel.
- **Read the text, not screenshots**, wherever you can. Use screenshots for handwriting and images, and zoom in on the relevant entry.
- **Write down the exact record URL** while the record is open. Finding it again later costs far more.
- **Some buttons work only as real clicks.** For example, JewishGen's results page has a "List N records" button for each database. It runs a script and opens the records in a new tab. A click sent from JavaScript can fail; a click at the button's position in a screenshot works.
- **Search narrow, don't page wide.** A surname plus a town gives a short list. Paging through a long results list inside a frame is slow and can time out.
- **MyHeritage searches can be opened by URL.** In the search page's `qname` parameter, `Name+fn.<first>+fnmo.1+ln.<last>+lnmo.3` sets the name and how strictly it must match. `&qevents-event1=Event+et.any+ep.<place>+epmo.similar&qevents=List` limits it to a place.
- **Read a headstone from the thumbnail.** BillionGraves' full-size photos need a paid plan, but the thumbnail on the record page is often readable. Zoom in and take a screenshot of it.
- **Return only the fields you need from page scripts.** Some browser tools hide output that looks like cookies or URL query strings. Return names, dates and record ids, not whole URLs.
