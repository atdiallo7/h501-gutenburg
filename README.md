# h501-gutenberg

Week 4 exercises: a small Python package, `tt_gutenberg`, for the
[TidyTuesday Project Gutenberg data](https://github.com/rfordatascience/tidytuesday/blob/main/data/2025/2025-06-03/readme.md) (2025-06-03).

## setup

Create the environment (at least `ipykernel`, `pandas` and `seaborn`):

```
conda create -n h501-gutenberg python=3.12 ipykernel pandas seaborn
```

Then open *gutenberg.ipynb* with the `h501-gutenberg` kernel.

## package

- `tt_gutenberg/data.py`: loads the authors, languages and metadata tables from the TidyTuesday URLs.
- `tt_gutenberg/transform.py`: joins those tables into one row per (work, language) with the author's details, and cleans up blank names.
- `tt_gutenberg/authors.py`: `list_authors(by_languages=True, alias=True)` returns author aliases from most to fewest translations. With `by_languages=True`, an author's translation count is the number of distinct languages their works are available in; with `by_languages=False`, every (work, language) edition counts. Authors without an alias are left out.

```python
from tt_gutenberg.authors import *

list_authors(by_languages=True, alias=True)
```

## tests

The `tests` folder has unit tests that use a small made-up dataset (no download needed). Run them from the repository folder with:

```
python -m unittest -v
```
