# jaidenwin.com

Source for [jaidenwin.com](https://jaidenwin.com). The site is plain HTML in `docs/`, served by GitHub Pages from the `main` branch.

## Where things live

- `content.py`: all the text, links, news items, honors, experience, project list and page titles. Most edits happen here.
- `code/*.tsx`: the interactive sections (project demos, galleries, case-study panels, the FPGA finder). These are the React components from the old Framer site. The build renders them to HTML and `docs/assets/site.js` makes them interactive in the browser.
- `static/site.css`: the page styles.
- `media/`: new images or files. Refer to them in `content.py` as `media/<file name>`.
- `framer-assets/`: copies of every image, PDF and video the Framer site served, so a build never needs Framer.

## Build and publish

```bash
npm install
python3 -m pip install pillow
python3 build.py
```

That writes the whole site to `docs/` for jaidenwin.com. Commit `docs/` with your change and push; GitHub Pages updates the site a minute or two later.

To build a test copy for `javajaiden.github.io/jaidenwin.com/` instead:

```bash
python3 build.py --base /jaidenwin.com --host javajaiden.github.io
```

Test builds ask search engines not to index them and point them at jaidenwin.com.

## Page addresses

The pages keep their Framer addresses: `/experience`, `/my-works` (projects), `/exploration` (FPGA demos), `/contact` and `/project/<name>`.
