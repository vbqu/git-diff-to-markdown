# Git Diff to Markdown · PatchBrief

**Turn a Git diff into a focused set of review notes.** Built by [vbqu](https://github.com/vbqu).

Click the exact line you want changed. When you finish, copy a Markdown brief for a teammate or a coding assistant. Deleted lines retain their old line numbers. The review stays in your tab.

[Download the app and source](https://github.com/vbqu/git-diff-to-markdown/archive/refs/heads/main.zip) · [MIT license](LICENSE)

![PatchBrief with an inline review note on an empty-cart edge case](preview.png)

## First review in a minute

1. Extract the ZIP and open **index.html**. The built-in example shows a small shopping cart change. Try editing the yellow note.
2. Run one of the commands below in your repository. Click **Import diff** to paste the output or load a UTF-8 patch file.
3. Click a line to add a note. Mark files reviewed and jump to the next unchecked file.
4. Click **Export review** to copy or save Markdown. File paths and notes are included. Annotated source lines are opt-in. Read the preview before sharing.

~~~sh
# Staged and unstaged changes to tracked files
git diff --no-color HEAD

# Compare the current branch to main
git diff --no-color main...HEAD

# Save a patch with Git's own output encoding
git diff --no-color --output=changes.diff HEAD
~~~

## What you get

~~~md
## src/cart.ts (reviewed)

- new line 15 — Start reduce at 0 so an empty cart returns zero. Add an empty-cart test.
~~~

The export starts with a short instruction to preserve unrelated changes and report tests. Paste the result into your existing coding assistant or use it as a checklist.

## Optional Windows setup

Extract the full ZIP. Run **Install.cmd** and confirm the prompt. It copies the app under your local Programs folder and adds a Start menu launcher. The scripts are unsigned. You can read both scripts before running them or simply open the HTML file directly.

To uninstall, delete these paths.

- `%LOCALAPPDATA%\Programs\PatchBrief`
- `%APPDATA%\Microsoft\Windows\Start Menu\Programs\PatchBrief.cmd`

## Limits and privacy

No account, remote dependencies, analytics or model calls. The interface works offline. Export before closing or refreshing because notes are held in memory. Treat patches as private code. Review paths, notes and snippets before sharing.

Standard unified text diffs only. Combined merge diffs are unsupported. Binary content cannot be annotated. Git-quoted filenames may appear escaped. The file picker accepts up to 2 MB. Pasted input is limited to two million characters. Reviews are limited to 500 files and 18,000 hunk lines.

## Development

The complete app lives in index.html. The integration test uses Git, Python 3 and Playwright.

~~~sh
python -m pip install playwright
python -m playwright install chromium
python test.py
~~~

The test generates a real Git diff, checks deleted and added line references, Markdown downloads, offline use and narrow layouts, and refreshes preview.png. Set CHROMIUM to override the browser executable. The Windows setup scripts have not been tested on Windows.
