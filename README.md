# korovkina.uk

Personal site of Tatiana Korovkina, a Python backend engineer who also writes and teaches algorithms courses. [Русская версия README](README.ru.md).

It is a static site on GitHub Pages: no server, no database, no cookies or analytics. Everything that would normally need a backend runs at build time in Python or in the visitor's browser:

- **Articles** (`articles/`) are built from Markdown by `tools/build_articles.py`, with code tabs in several languages.
- **Python exercises** (`problems/`): 11 collections, 143 tasks. Visitors write and run real Python in the browser (Pyodide in a Web Worker, with a timeout), and the output is checked against the expected one.
- **Private course materials** (`course/`) are encrypted at build time with AES-256-GCM and decrypted in the browser with a key from the URL fragment, which browsers never send to a server. Lessons of the core course can be read as decks of one-screen cards with reading progress.
- **The English page for employers** (`en/backend/`); `en/` redirects there for now.

Built with [Claude Code](https://claude.com/claude-code). Code comments are in Russian.

## Layout

- `index.html` — the Russian home page; `en/backend/` — the English page for Python backend roles; `talks/` — talks; `articles/` — articles (generated); `problems/` — Python exercises (generated); `course/` — encrypted course materials (generated).
- `styles.css`, `site.js` — shared styles and scripts: code tabs, theme switch, video embeds and the fish (on the home page, in the menu, over code tabs, as a reading-progress indicator).
- `fonts/` — self-hosted fonts, so the site makes no requests to Google Fonts.
- `CNAME` — the custom domain.
- `404.html` — the "fish swam away" page for unknown addresses (it uses absolute paths). A fish binary-searches the requested address in the list of the site's pages (the `data-pages` attribute). **When you add a new public page, add it to that list and keep it sorted.** Don't add the private `/course/` there.

The theme (light or dark) follows the system setting by default; the switch in the header remembers the choice in the visitor's localStorage (key `theme`). The switch is also in the article template `tools/build_articles.py`.

Only articles, exercises and course materials are generated; everything else is plain HTML.

## Adding a talk

Open `talks/index.html`, copy a `<li class="talk">…</li>` block and change the video ID in `data-yt` (the part of the link after `watch?v=`), the date (in `<time>` and in `aria-label`), the YouTube link, the title and the description. Put new talks first.

A video loads from YouTube (via youtube-nocookie.com) only after the visitor clicks the cover; until then the page makes no requests to YouTube.

## Adding or updating an article

Articles are Markdown files in `content/articles/`; the pages in `articles/` are built from them:

1. Put the `.md` file into `content/articles/` (images, `.png` or `.svg`, go next to it; link to them as `../images/name.png`).
2. Add the article to `content/articles/articles.toml`: slug (address), file, title, description.
3. From the site root: `python3 -m pip install markdown` (once), then `python3 tools/build_articles.py`.
4. Push the changes to GitHub.

Don't edit the HTML in `articles/` by hand: the next build overwrites it.

## Private course materials (/course)

`korovkina.uk/course/` with the core course, the advanced course and a demo lesson opens only with a link that carries the key: `https://korovkina.uk/course/#KEY`.

- GitHub only stores ciphertext: the files can't be read without the key, even in the repository. Each page is encrypted with AES-256-GCM and bound to its own path, so a page can't be swapped for another.
- The browser never sends the part after `#` to the server. `course.js` decrypts the page in the browser, remembers the key in the student's localStorage and removes it from the address bar, so the student can then follow ordinary links between lessons.
- Sources live in `course-src/`, which is **not part of this repository** (it is in `.gitignore`): it is a separate private repository `korovkina/korovkina-course` with the courses in the format of the Shortcut learning platform, `site.toml` listing the courses for the site, the key `.key` and a detailed README (in Russian).
- On a new machine, from the site root: `git clone https://github.com/korovkina/korovkina-course.git course-src`.
- Build: `python3 -m pip install markdown cryptography` (once), then `python3 tools/build_course.py`. The script rebuilds `course/` and prints the link for students.
- New key if the link leaks: `python3 tools/build_course.py --new-key` (the old link stops working).
- Lessons listed under `cards` in `site.toml` (`cards = true` means every lesson of a course except practice pages and task statements, which always stay on one page) are shown as cards: `split_cards` in the build script cuts the lesson by its headings, `course.js` shows one card per screen, and the reading-progress fish in the header shows the share of cards opened.

The site doesn't link to the course pages, and search engines are told not to index them.

## Python exercises (/problems)

The public section `korovkina.uk/problems/` with collections of exercises. Solutions run right in the browser: it is real Python (Pyodide) stored in `pyodide/314.0.7/` and loaded on the first click on "Run" (about 13 MB, then from the browser cache).

1. A collection is a regular `.py` file (originals are in `~/Documents/ShortcutEdu/issues`, copies without solutions in `content/problems/`): tasks are in `'''…'''` strings (number and title, statement, "Expected output:", "Useful:"), each followed by starter code with data. The format is described at the top of `tools/build_problems.py`.
2. Add the collection to `content/problems/problems.toml`: slug (address), file, title, description.
3. From the site root: `python3 tools/build_problems.py --from ~/Documents/ShortcutEdu/issues` takes the latest collections from that folder and builds the pages. Keep your own solutions at the end of the file after the line `# ===== Решения`: they are cut off when the file is copied into the repository and never reach GitHub. Without `--from`, the script rebuilds what is already in `content/problems/`.
4. Add the new address to the `data-pages` list in `404.html`.
5. A sample solution for each task lives in `content/problems/solutions/<collection file>`, in `# ===== N` blocks (a full program with the starter data). Visitors see it under a task only after they solve the task themselves. To check all samples, run `python3 tools/check_solutions.py`: it runs each one and compares the output with the expected one.

Output is compared with the expected one ignoring trailing spaces; `defaultdict(<class …>, {…})` and `Counter({…})` count as a plain dict `{…}` (key order doesn't matter for `Counter`, since it prints keys by descending count). Solutions and "solved" marks are stored only in the visitor's browser. Each solved task adds a fish to the aquarium under the task list; when all tasks are solved, a postcard appears at the bottom of the page (drawn in the browser; it can be downloaded or sent via "Share"). The home page doesn't link to this section yet.

How it works: `problems.js` is the editor and the checker, `problems/worker.js` runs the code in a separate thread (an infinite loop is stopped after 10 seconds). To update Pyodide, put the files of the new version from the `pyodide` npm package into `pyodide/<version>/` and change the version in `problems/worker.js`. Locally the section only works through a web server (`python3 -m http.server`), not by opening the file directly.

## Link preview image

Twitter, Telegram and other services show `og.png` (Russian pages) or `og-en.png` (English) in link previews, 1200×630. The cover template is `tools/og-card.html`. To rebuild the images after editing it, from the site root:

```sh
C="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$C" --headless=new --hide-scrollbars --allow-file-access-from-files --force-device-scale-factor=1 --window-size=1200,630 --virtual-time-budget=3000 --screenshot=og.png "file://$PWD/tools/og-card.html"
"$C" --headless=new --hide-scrollbars --allow-file-access-from-files --force-device-scale-factor=1 --window-size=1200,630 --virtual-time-budget=3000 --screenshot=og-en.png "file://$PWD/tools/og-card.html#en"
```

The cover photo comes from `images/tatiana.jpg`; without `--allow-file-access-from-files` Chrome won't load it.

## Viewing locally

Open `index.html` in a browser. For the Python exercises, run `python3 -m http.server` from the site root and open http://localhost:8000.

## Publishing: GitHub Pages + a domain on Cloudflare

### 1. GitHub

1. Turn on two-factor authentication for the GitHub account.
2. Create a public repository, for example `korovkina-site`, and upload the contents of this folder, including `CNAME`.
3. Settings → Pages → Source: "Deploy from a branch", branch `main`, folder `/ (root)`.
4. Custom domain should be `korovkina.uk`: GitHub takes it from `CNAME`; if it doesn't, enter it by hand.

### 2. Cloudflare: DNS records

dash.cloudflare.com → domain `korovkina.uk` → DNS → Records.

First delete any `A`, `AAAA` and `CNAME` records for `korovkina.uk` and `www` (for example, a parking page left after the purchase).

Then add five records, each with Proxy status set to the grey cloud, "DNS only":

| Type | Name | Value |
|---|---|---|
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| CNAME | `www` | `YOUR-LOGIN.github.io` |

The `A` addresses are the official GitHub Pages addresses. Check them against GitHub's documentation, "Managing a custom domain for your GitHub Pages site", before setting them up.

"DNS only" is needed for two reasons: GitHub issues the HTTPS certificate itself, and visitors go straight to GitHub, bypassing Cloudflare's network (which is unreliable from Russia).

### 3. Protecting the domain

GitHub → account Settings → Pages → Verified domains → Add a domain → `korovkina.uk`. GitHub shows a TXT record: add it in Cloudflare (DNS → Records as well). This stops anyone else from attaching your domain to their site.

### 4. HTTPS

Wait from a few hours to a day for DNS to update. Then turn on "Enforce HTTPS" in Settings → Pages. Check that both addresses open: https://korovkina.uk and https://www.korovkina.uk.

### 5. Cloudflare account

Turn on two-factor authentication and check the card expiry date for the domain's auto-renewal.
