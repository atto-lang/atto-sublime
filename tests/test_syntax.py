import pathlib
import unittest

import regex
import yaml

ROOT = pathlib.Path(__file__).resolve().parents[1]
with (ROOT / "AttoLang.sublime-syntax").open(encoding="utf-8") as stream:
    text = stream.read()
grammar = yaml.safe_load(text.replace("%YAML 1.2\n", "", 1))


class SyntaxTests(unittest.TestCase):
    def test_registration_and_literal_precedence(self):
        self.assertEqual(grammar["name"], "AttoLang")
        self.assertEqual(grammar["file_extensions"], ["atto", "ores"])
        self.assertEqual(grammar["scope"], "source.atto")
        self.assertEqual([p["include"] for p in grammar["contexts"]["main"][:3]],
                         ["comments", "symbols", "strings"])

    def test_modern_callable_keyword_boundaries(self):
        rules = {r["scope"]: r["match"] for r in grammar["contexts"]["main"]
                 if "scope" in r and "match" in r}
        entity = regex.compile(rules["keyword.entity.atto"])
        effect = regex.compile(rules["keyword.effect.atto"])
        for word in ["mtd", "fnc", "routine"]:
            self.assertIsNotNone(entity.fullmatch(word))
        for word in ["pure", "defer", "recover", "panic", "raise", "throw"]:
            self.assertIsNotNone(effect.fullmatch(word))
        for identifier in ["mtd_extra", "_mtd", "method", "pure2", "pure_value"]:
            self.assertIsNone(entity.search(identifier))
            self.assertIsNone(effect.search(identifier))

    def test_compound_keyword_and_nested_comment_contract(self):
        patterns = [r for r in grammar["contexts"]["main"]
                    if r.get("scope") == "keyword.concurrency.atto"]
        compound = regex.compile(patterns[0]["match"])
        self.assertTrue(compound.fullmatch("nb-select"))
        for source in ["nb-select_more", "xnb-select", "nb-select-unsafe"]:
            self.assertFalse(compound.search(source))
        self.assertTrue(any(r.get("push") == "block-comment"
                            for r in grammar["contexts"]["block-comment"]))
        self.assertTrue(any(r.get("pop") is True
                            for r in grammar["contexts"]["block-comment"]))

    def test_current_compiler_words_have_rules(self):
        rules = [regex.compile(r["match"]) for r in grammar["contexts"]["main"] if "scope" in r]
        for word in ["susp", "ifnot", "unless", "export", "as", "new", "then", "over", "from",
                     "of", "is", "eq", "neq", "!eq", "stop!", "\u29d6", "\u2202", "\u00ac",
                     "0xFF_00", "0o17", "0b1010", "1_000", "1.5e-3", "2i", "60ms"]:
            self.assertTrue(any(r.fullmatch(word) for r in rules), word)
        for word in ["stop", "susp_end", "unless2", "ms"]:
            self.assertFalse(any(r.fullmatch(word) for r in rules), word)

    def test_tagged_template_and_raw_string_close_on_their_own_opener(self):
        contexts = grammar["contexts"]
        self.assertIn(r"\1\|", [r.get("match") for r in contexts["tagged-template"]])
        self.assertIn(r"\2\1(?!\|)", [r.get("match") for r in contexts["raw-string"]])


if __name__ == "__main__":
    unittest.main()
