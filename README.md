# Portfolio

A small static-site generator (Python + Jinja) that renders a terminal-styled
personal portfolio. Content lives in `site.yaml` and `posts/projects/*.md`;
`src/build.py` compiles everything into `./dist`.

```
.
├── site.yaml               # all your details: about, experience, skills, links
├── posts/projects/*.md     # one markdown file per project (frontmatter + bullets)
├── public/                 # static assets copied as-is (favicon, images)
├── src/
│   ├── build.py            # the generator
│   ├── dev-server.py       # local preview with live rebuild
│   └── templates/          # Jinja templates
│       ├── layout.html     # page shell (fonts, theme, header/footer)
│       ├── index.html      # section layout
│       └── components/     # reusable macros (fieldset, button)
├── requirements.txt
└── .github/workflows/deploy.yml   # auto-deploy to GitHub Pages on push
```

## Run locally (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src\dev-server.py
```

Open http://localhost:8000. Edit `site.yaml` or any file under `posts/` and the
page rebuilds automatically — just refresh the browser.

To build once without the server:

```powershell
python src\build.py
```

## Edit your content

- **Text / links / skills / experience** → `site.yaml`
- **Add a project** → drop a new `posts/projects/N-name.md` (copy an existing one;
  `order` controls position). No code changes needed.

## Deploy

Pushing to `main` triggers `.github/workflows/deploy.yml`, which builds the site
and publishes `dist/` to GitHub Pages. Enable it once under
**Settings → Pages → Build and deployment → Source: GitHub Actions**.
