# Plots

Python 3 scripts that draw the figures used in the blog articles.

Scripts are grouped by `year/month/topic`. Newer scripts write the image straight into the asset folder of the article that uses it, under `source/_posts/`, so each figure is stored only once.

## Setup

Run these from the `plots/` folder:

```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
pip3 install -r requirements.txt
```

## Usage

```bash
source venv/bin/activate
python 2026/08/spherical-harmonics/sh_basis_pyramid.py
```
