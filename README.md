# samiali38183.github.io

Sami Ali's security engineering portfolio, with project case studies and résumés. [Live site](https://samiali38183.github.io/).

## Quick start

From the repository root, run:

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/`. The generated HTML is committed, so the preview needs no build step. To check links separately, install `requests` and run `python scripts/check_links.py` (the check also makes HTTP requests). To check the live site and the links in the GitHub profile README, run:

```sh
python scripts/check_links.py https://samiali38183.github.io https://raw.githubusercontent.com/samiali38183/samiali38183/main/README.md
```

## Design

Plain HTML and CSS, one [shared stylesheet](assets/css/site.css), and a small optional script for copy buttons. The site works with JavaScript disabled. See the [design system](docs/DESIGN_SYSTEM.md).

- `content/` holds the prose and `content/data/` the project data; `scripts/build.py` (with `pages.py` and `components.py`; `scripts/og/make_og.py` renders the Open Graph cards) generates the pages and wraps them with the shared header, footer and meta tags, and writes the redirect pages, `sitemap.xml` and `robots.txt`. The generated HTML is committed, so serving the site needs no build step. Edit `content/`, then run `python scripts/build.py`.
- `scripts/check_facts.py` re-derives the numbers shown on the site from the project repos and GitHub.
- `scripts/capture_sinkline_bench.py` and `scripts/test_bench_sinkline.mjs` record and check the real `sinkline scan` outputs shown in the sinkline page's interactive bench (`assets/data/`).
- `resume.pdf` (Security Engineering) and `resume-red-team.pdf`; `assets/certs/` holds certificate PDFs.

## Limitations

This is a static site. Its case studies show recorded results and link to the source repositories; previewing the site does not rerun those evaluations. The link checker verifies reachability, not the accuracy of case-study claims.
