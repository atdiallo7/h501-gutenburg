from tt_gutenberg.data import author_languages


def _clean_names(names):
    '''Strip whitespace and turn blank names into missing values.'''
    names = names.astype("string").str.strip()
    return names.mask(names == "")


def translation_counts(by_languages=True, alias=True):
  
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
    '''
    return translation_counts(by_languages, alias).index.tolist()
