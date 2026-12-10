from functools import lru_cache

import pandas as pd


def _read_tidytuesday(name):
    '''Read one of the TidyTuesday Gutenberg CSV files (2025-06-03).'''
    url = ("https://raw.githubusercontent.com/rfordatascience/tidytuesday/"
           f"main/data/2025/2025-06-03/{name}.csv")
    return pd.read_csv(url)


@lru_cache(maxsize=None)
def _load(name):
    # Download each file once per session
    return _read_tidytuesday(name)


def load_authors():
    '''Return the Gutenberg authors table (one row per author).'''
    return _load("gutenberg_authors").copy()


def load_languages():
    '''Return the Gutenberg languages table (one row per work/language).'''
    return _load("gutenberg_languages").copy()


def load_metadata():
    '''Return the Gutenberg metadata table (one row per work).'''
    return _load("gutenberg_metadata").copy()
