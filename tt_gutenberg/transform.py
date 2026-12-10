from tt_gutenberg.data import load_authors, load_languages, load_metadata


def clean_names(names):
    '''Strip whitespace and turn blank names into missing values.'''
    names = names.astype("string").str.strip()
    return names.mask(names == "")


def author_languages():
    '''
    Return one row per (work, language) with the work's author details.

    Works with no listed author are dropped.
    '''
    metadata = load_metadata()[["gutenberg_id", "gutenberg_author_id"]]
    metadata = metadata.dropna(subset=["gutenberg_author_id"])
    metadata["gutenberg_author_id"] = (
        metadata["gutenberg_author_id"].astype(int))

    languages = load_languages()[["gutenberg_id", "language"]]
    authors = load_authors()[["gutenberg_author_id", "author", "alias",
                              "birthdate"]]

    return (metadata
            .merge(languages, on="gutenberg_id")
            .merge(authors, on="gutenberg_author_id"))
