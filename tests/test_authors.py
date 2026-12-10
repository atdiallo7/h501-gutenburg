import unittest
from unittest.mock import patch

import pandas as pd

from tt_gutenberg.authors import list_authors, translation_counts
from tt_gutenberg.transform import author_languages, clean_names

# A tiny stand-in for the TidyTuesday tables, so tests run offline
AUTHORS = pd.DataFrame({
    "gutenberg_author_id": [1, 2, 3, 4],
    "author": ["Author A", "Author B", "Author C", "Author D"],
    "alias": ["Alias A", "Alias B", None, "  "],
    "birthdate": [1800, 1850, 1900, 1950],
})
METADATA = pd.DataFrame({
    "gutenberg_id": [10, 11, 12, 13, 14],
    "gutenberg_author_id": [1, 1, 2, 3, None],
})
LANGUAGES = pd.DataFrame({
    "gutenberg_id": [10, 10, 11, 11, 12, 13, 14],
    "language": ["en", "fr", "en", "de", "en", "es", "en"],
})


def fake_tables(test):
    '''Patch the loaders that transform.py uses with the tables above.'''
    for name, table in [("load_authors", AUTHORS),
                        ("load_metadata", METADATA),
                        ("load_languages", LANGUAGES)]:
        patcher = patch(f"tt_gutenberg.transform.{name}",
                        return_value=table.copy())
        patcher.start()
        test.addCleanup(patcher.stop)


class TestTransform(unittest.TestCase):
    def setUp(self):
        fake_tables(self)

    def test_author_languages_joins_tables(self):
        data = author_languages()
        # Work 14 has no author, so its row is dropped
        self.assertEqual(len(data), 6)
        self.assertNotIn(14, data["gutenberg_id"].tolist())
        self.assertIn("alias", data.columns)

    def test_clean_names_blanks_become_missing(self):
        names = clean_names(pd.Series([" Alias A ", "", "  ", None]))
        self.assertEqual(names[0], "Alias A")
        self.assertTrue(names[1:].isna().all())


class TestListAuthors(unittest.TestCase):
    def setUp(self):
        fake_tables(self)

    def test_returns_list_of_aliases(self):
        result = list_authors(by_languages=True, alias=True)
        self.assertIsInstance(result, list)
        self.assertTrue(all(isinstance(name, str) for name in result))

    def test_ordered_most_to_fewest_languages(self):
        # Alias A: en, fr, de (3 languages); Alias B: en (1)
        self.assertEqual(list_authors(by_languages=True, alias=True),
                         ["Alias A", "Alias B"])
        counts = translation_counts(by_languages=True, alias=True)
        self.assertEqual(counts.tolist(), [3, 1])

    def test_missing_and_blank_aliases_left_out(self):
        result = list_authors(by_languages=True, alias=True)
        self.assertNotIn(None, result)
        self.assertNotIn("", result)
        self.assertEqual(len(result), 2)

    def test_by_editions_counts_every_language_row(self):
        # Alias A has 4 (work, language) editions; Alias B has 1
        counts = translation_counts(by_languages=False, alias=True)
        self.assertEqual(counts.tolist(), [4, 1])

    def test_author_names_when_alias_false(self):
        self.assertEqual(list_authors(alias=False),
                         ["Author A", "Author B", "Author C"])


if __name__ == "__main__":
    unittest.main()
