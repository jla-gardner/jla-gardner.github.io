# jla-gardner.github.io

Personal website built from simple YAML and Markdown files in `content/`.

## Editing content

Edit any file in `content/`:

- `content/site.yaml` — name, role, avatar, social links, hobby photos
- `content/about.md` — bio paragraphs
- `content/code.yaml` — open-source packages
- `content/publications.yaml` — themed publication list
- `content/experience.yaml` — work history
- `content/education.yaml` — degrees, theses, prizes
- `content/hobbies.md` — hobbies text

Then rebuild `index.html`:

```bash
uv run scripts/build.py
```

Preview locally at `http://127.0.0.1:8000`:

```bash
uv run scripts/build.py --serve
```

Commit the changes (including the regenerated `index.html`) and push to `main` to deploy on GitHub Pages.
