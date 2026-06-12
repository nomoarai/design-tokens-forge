import json
import unittest

from design_tokens_forge.forge import flatten, to_css, to_style_dictionary, forge


SAMPLE = {
    "name": "Acme",
    "color": {"primary": "#2D6CDF", "ink": "#11161D"},
    "spacing": {"md": "16px"},
}


class FlattenTests(unittest.TestCase):
    def test_flatten_joins_nested_keys_with_dash(self):
        self.assertEqual(
            flatten(SAMPLE),
            {"color-primary": "#2D6CDF", "color-ink": "#11161D", "spacing-md": "16px"},
        )

    def test_meta_keys_are_skipped(self):
        self.assertNotIn("name", flatten(SAMPLE))

    def test_values_are_stringified(self):
        self.assertEqual(flatten({"z": {"index": 10}}), {"z-index": "10"})


class CssTests(unittest.TestCase):
    def test_css_wraps_tokens_in_root_block(self):
        css = to_css({"color-primary": "#2D6CDF"})
        self.assertIn(":root {", css)
        self.assertIn("--color-primary: #2D6CDF;", css)


class StyleDictionaryTests(unittest.TestCase):
    def test_leaf_values_become_value_objects(self):
        sd = to_style_dictionary(SAMPLE)
        self.assertEqual(sd["color"]["primary"], {"value": "#2D6CDF"})
        self.assertNotIn("name", sd)


class ForgeTests(unittest.TestCase):
    def test_forge_produces_all_artifacts(self):
        out = forge(SAMPLE)
        self.assertEqual(
            set(out), {"tokens.css", "tokens.json", "tokens.style-dictionary.json"}
        )
        # tokens.json round-trips to the flattened map
        self.assertEqual(json.loads(out["tokens.json"]), flatten(SAMPLE))


if __name__ == "__main__":
    unittest.main()
