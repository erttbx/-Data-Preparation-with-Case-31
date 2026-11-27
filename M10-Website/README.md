# Yujia Luo — Hands-on Website Practice

Four separate Quarto pages: Home, Dashboard, CSS/SCSS, and Listings.

## Reproduce

1. Install Quarto and Python 3.10+.
2. `python -m pip install -r requirements.txt`
3. `python build_dashboard.py`
4. `quarto render`
5. Open `docs/index.html` or preview with `quarto preview`.

The Python script executes all authored analysis chunks in `source/dashboard-template.md` and generates `dashboard.qmd`, SVG figures, and `data/dashboard-metrics.json`. The script does not require a Jupyter kernel. Quarto compiles `theme.scss`, generates the native dashboard, and builds the project listing.

## Data

`data/case31.csv` is an unchanged copy of `YL_Case31_cleaned_preview.csv` from the parent repository. It has 128 records. Questionnaire item labels and response codes come from Case Exhibit 31.1 and 31.2 (printed pages 707–709). The source narrative and supplied file disagree on record count; the dashboard explicitly reports that limitation.

## Assignment scope

This is the Hands-on Website Practice assignment (called M10 in the instruction page and M11 on the supplied Canvas submission page). It is separate from the Portfolio Website Project Proposal. SEO and GA4 listing entries are proposals, not completed empirical studies.

## Personal profile

The homepage uses the portrait and introduction supplied on November 27, 2026: MSDM Class of 2027, interest in AI for one-person businesses, AI-powered entrepreneurship and website development, true-crime series, collaborative teamwork, and CPP email.

## Publishing

The project is contained in its own folder in the existing Case 31 repository. The rendered `docs/` directory is served by the repository's existing GitHub Pages publication. The submission page supplies direct website and repository links.
