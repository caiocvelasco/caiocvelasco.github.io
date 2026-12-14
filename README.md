# Caio Velasco — Personal Website

Personal portfolio built with [Quarto](https://quarto.org/). Production source is `main`, deployed via GitHub Actions to GitHub Pages. The old Jekyll source is preserved in `backup-jekyll-2026`.

## Edit and preview

```bash
git switch feature/homepage-reorganization
quarto preview
```

Edit `index.qmd` for content, `styles.css` for appearance, and `_quarto.yml` for navigation and render configuration. See [case study standards](projects/README.md).

Preview branches do not deploy. The validation workflow renders the site, runs desktop and mobile browser tests, and uploads a review artifact. On main only it deploys and checks the live release. Do not merge preview work until approved.

For current implementation and pending tasks see [PROJECT_STATE.md](PROJECT_STATE.md).
