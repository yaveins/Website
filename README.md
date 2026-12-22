# Yaveins

Yaveins is an AI-driven brand building agency started by Avi and Yash in Noida. It helps businesses win new customers (brand building) and keep repeat customers (AI bots).

## What's in this repo

| Path | What it is |
| --- | --- |
| `website/index.html` | The Yaveins landing page. One self-contained HTML file (fonts load from Google Fonts). |
| `docs/offerings-pricing-plan.md` | Offerings, pricing and portfolio plan |
| `docs/sales-kit.md` | Sales kit for closing the first client |
| `docs/launch-kit.md` | Launch kit: name check, bios, Instagram and LinkedIn posts, video scripts |
| `docs/lead-list.csv` | Lead list (Noida, Greater Noida, East Delhi), exported from the Google Sheet on Dec 21, 2026 |

## Running locally

From the repo root:

```bash
python3 -m http.server 8080 --bind 127.0.0.1 --directory website
```

Then open http://localhost:8080. (In Claude Code this is the `yaveins-site` config in `.claude/launch.json`.)

## Working with git

- `main` is what's live. Make changes on a short-lived branch (for example `site/new-hero` or `docs/pricing-update`), then open a pull request into `main`.
- Keep commits small, with a message that says what changed and why.
- Never commit secrets (`.env` files are ignored).

## Editing the website

Edit `website/index.html` directly on GitHub (open the file, then the pencil icon) or locally, and open it in a browser to preview.

The contact form is a placeholder: it shows a thank-you message but sends nothing yet. Connect it to a form service (for example Formspree or Netlify Forms) before relying on it.

## Publishing with GitHub Pages

In the repo's **Settings > Pages**, set the source to "Deploy from a branch", branch `main`, folder `/ (root)`. The site will be at `https://<username>.github.io/yaveins/website/`.

## Note

The documents here are exports. The originals were written on Dec 21, 2026; edits made here won't flow back to them, and vice versa.
