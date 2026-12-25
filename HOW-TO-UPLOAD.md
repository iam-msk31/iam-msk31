# How to publish this profile README

## 1. Folder structure (exactly like this)

```
iam-msk31/                 <- the repo name must equal your username
├── README.md
└── assets/
    ├── banner.svg          <- the profile card (photo is embedded inside this file)
    ├── about-banner.svg
    ├── projects-banner.svg
    ├── tech-stack-banner.svg
    ├── learning-banner.svg
    ├── experience-banner.svg
    ├── github-banner.svg
    ├── connect-banner.svg
    └── footer.svg
```

Your screenshots go in the same `assets/` folder later (for example `assets/store-block.png`).

## 2. Upload, the browser way (easiest)

1. Go to https://github.com/new
2. Repository name: **iam-msk31** — it must match your username exactly, and the repo must be **Public**.
3. Tick **Add a README file** and click **Create repository**.
4. In the new repo, click **Add file → Upload files**.
5. Drag in the whole `assets` folder, and the `README.md` from this pack.
6. Commit message: `add profile README` → **Commit changes**.
7. Open https://github.com/iam-msk31 — the README now shows on your profile page.

If GitHub asks about replacing the existing README.md, that is expected: the uploaded one replaces the default file.

## 3. Upload with git, if you prefer the terminal

```bash
git clone https://github.com/iam-msk31/iam-msk31.git
cd iam-msk31
# copy README.md and the assets folder into this directory
git add .
git commit -m "add profile README"
git push
```

## 4. Before you publish: the three placeholders

These are deliberately empty, because they are yours to fill:

| Where | What to do |
|---|---|
| Project cards | Each card has a commented-out screenshot line and link line. Add a real screenshot to `assets/` and a real link, then uncomment. Never publish a link or screenshot you do not have. |
| PocketWise | Write your own contribution line once the team agrees what can be public. |
| Experience | Add any award, ranking or certificate **only** if you actually hold it. |

## 5. Checklist: verify everything works

- [ ] Repo is named `iam-msk31`, is public, and the README is at the repo root (not in a subfolder).
- [ ] Profile page at https://github.com/iam-msk31 shows the banner, not a plain text README.
- [ ] All nine SVGs load: no broken-image icon in any section.
- [ ] The typing line under the banner animates (external service: `readme-typing-svg`).
- [ ] GitHub Stats card shows your stars, commits and rank (service: `github-readme-stats`).
- [ ] Streak card shows your current and longest streak (service: `streak-stats`).
- [ ] Top Languages card shows HTML / C++ / JavaScript.
- [ ] Contribution card shows the green yearly heatmap (service: `github-profile-summary-cards`).
- [ ] Tech badges all render in red (service: `shields.io`) and the icon row loads (service: `skillicons.dev`).
- [ ] GitHub badge opens https://github.com/iam-msk31.
- [ ] LinkedIn badge opens your profile: https://linkedin.com/in/mohammad-samar-5249292a6
- [ ] Check it on your phone: GitHub mobile app, or resize the browser window. The SVG banners scale to the width, the tables stack into two columns of text.
- [ ] Open the page in a private window, logged out, to confirm everything loads for strangers too.

## 6. External services used (and what happens if one is down)

Everything below is a public image URL, so nothing needs updating by hand. If one of these services is slow, only that card shows blank; the rest of the README still renders.

| Service | Used for |
|---|---|
| `github-readme-stats.vercel.app` | GitHub Stats card, Top Languages card |
| `streak-stats.demolab.com` | Contribution streak card |
| `github-profile-summary-cards.vercel.app` | Yearly contribution heatmap |
| `readme-typing-svg.demolab.com` | Typing animation under the banner |
| `img.shields.io` | Tech stack badges, contact badges |
| `skillicons.dev` | Icon row in the tech stack |

If you ever want zero external dependencies, delete those blocks: the nine custom SVGs in `assets/` are all self-contained and will always render.

## 7. Changing the photo in the profile card

The portrait is embedded inside `assets/banner.svg` as a base64 image, so the card renders anywhere with no extra file. To swap the photo:

1. Crop your new photo to roughly **520 x 615** pixels (portrait, plain dark background works best).
2. Open `assets/banner.svg` in VS Code and find the long line starting `<image href="data:image/jpeg;base64,`.
3. Replace everything after `base64,` up to the closing `"` with the new base64 string.
   On the command line: `base64 -w0 newphoto.jpg` and paste the output.
4. Commit and reload your profile.

## 8. Editing the banners later

Each SVG is plain text. Open it in VS Code and change the text inside the `<text>` tags:

```xml
<text x="64" y="58" ... >ABOUT ME</text>
```

Keep the `font-family` values as they are: GitHub renders SVGs without loading web fonts, so the fonts listed are the ones that exist on most machines.
