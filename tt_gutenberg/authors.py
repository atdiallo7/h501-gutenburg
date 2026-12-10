from tt_gutenberg.data import author_languages


def _clean_names(names):
    '''Strip whitespace and turn blank names into missing values.'''
    names = names.astype("string").str.strip()
    return names.mask(names == "")


def translation_counts(by_languages=True, alias=True):
    '''
    Count translations for each author (or author alias).

    Parameters
    ----------
    by_languages : bool, optional
        If True (default), count the distinct languages an author's works
        are available in. If False, count every (work, language) edition.
    alias : bool, optional
        If True (default), group by the author's alias; authors without an
        alias are left out. If False, group by the author's name.

    Returns
    -------
    pandas.Series
        Translation counts indexed by alias (or author), sorted from most to
        fewest translations, with ties in alphabetical order.
    '''
    data = author_languages()
    name_column = "alias" if alias else "author"
    data[name_column] = _clean_names(data[name_column])
    data = data.dropna(subset=[name_column])

    grouped = data.groupby(name_column)["language"]
    counts = grouped.nunique() if by_languages else grouped.size()
    counts = counts.rename("translations")

    order = (counts.reset_index()
             .sort_values(["translations", name_column],
                          ascending=[False, True]))
    return order.set_index(name_column)["translations"]


def list_authors(by_languages=True, alias=True):
    '''
    List authors (or aliases) from most to fewest translations.

    See `translation_counts` for what the arguments mean.

    Returns
    -------
    list of str
    '''
    return translation_counts(by_languages, alias).index.tolist()
