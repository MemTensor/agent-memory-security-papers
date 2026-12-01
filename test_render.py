import json
import unittest

from render import ROOT, openreview_matches, paper_identifiers, render_curated, render_frontier, source_key, validate


class PaperIdentityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.papers = json.loads((ROOT / "papers.json").read_text(encoding="utf-8"))
        cls.reference = next(p for p in cls.papers if p["name"] == "LongMemEval")

    def test_preprint_resubmission_of_conference_paper(self):
        candidate = dict(self.reference, name="New submission", title="A revised title",
                         bibkey="", id="arxiv:2410.10813", source="https://arxiv.org/abs/2410.10813v1")
        candidate.pop("arxiv_url")
        with self.assertRaisesRegex(ValueError, "duplicate paper identifier"):
            validate([self.reference, candidate])

    def test_duplicate_doi_from_source_and_alias(self):
        first = dict(self.reference, aliases=["doi:10.1000/example"])
        other = dict(self.reference, id="bib:other", bibkey="other", title="Other title",
                     name="Other", source="https://doi.org/10.1000/EXAMPLE")
        other.pop("arxiv_url")
        with self.assertRaisesRegex(ValueError, "duplicate paper identifier"):
            validate([first, other])

    def test_unversioned_secondary_link(self):
        with self.assertRaisesRegex(ValueError, "fixed arXiv version"):
            validate([dict(self.reference, arxiv_url="https://arxiv.org/abs/2410.10813")])

    def test_arxiv_id_must_agree_with_versioned_link(self):
        with self.assertRaisesRegex(ValueError, "matching, versioned"):
            validate([dict(self.reference, id="arxiv:2005.11401")])

    def test_preprint_doi_and_publisher_doi_variants(self):
        for name, doi in [
            ("LongMemEval", "10.48550/arXiv.2410.10813"),
            ("BenchPreS", "10.18653/2026.emnlp-main.1040"),
            ("BenchPreS", "10.18653/v1/2026.emnlp-main.1040"),
            ("MemGov", "10.18653/v1/2026.aacl-long.246"),
        ]:
            original = next(p for p in self.papers if p["name"] == name)
            for host in ("doi.org", "dx.doi.org", "www.doi.org"):
                with self.subTest(name=name, doi=doi, host=host):
                    other = dict(original, id="bib:submission", bibkey="", name="Submitted",
                                 title="Changed title", aliases=[], source=f"https://{host}/{doi}?utm_source=alert")
                    other.pop("arxiv_url", None)
                    for order in ([original, other], [other, original]):
                        with self.assertRaisesRegex(ValueError, "duplicate paper identifier"):
                            validate(order)

    def test_conference_url_tracking_and_openreview_identity(self):
        original = self.reference
        other = dict(original, id="bib:submission", name="Submitted", title="Revised",
                     aliases=[], bibkey="", source=original["source"] + "?utm_source=alert#abstract")
        other.pop("arxiv_url")
        with self.assertRaisesRegex(ValueError, "duplicate source"):
            validate([original, other])
        forum = "https://openreview.net/forum?id="
        self.assertNotEqual(source_key(forum + "AAA"), source_key(forum + "BBB"))
        self.assertEqual(source_key(forum + "AAA"), source_key(forum + "AAA&utm_source=alert"))

    def test_promotion_preserves_v6_count(self):
        curated = [p for p in self.papers if p["pool"] == "curated"]
        candidate = dict(self.reference, survey=[])
        page = render_curated(curated + [dict(candidate, pool="curated")])
        count = sum(bool(p["survey"]) for p in curated)
        self.assertIn(f"{count} of the 140 references in v6", page)
        self.assertIn(f"Additional papers reviewed since v6: {len(curated) - count + 1}", page)

    def test_publisher_referrals_and_www_aliases(self):
        for url in ("https://proceedings.iclr.cc/paper_files/paper/2025/hash/item.html",
                    "https://aclanthology.org/2026.emnlp-main.1040/"):
            self.assertEqual(source_key(url), source_key(url + "?ref=newsletter"))
        self.assertNotEqual(source_key("https://example.org/doc?ref=a"),
                            source_key("https://example.org/doc?ref=b"))
        for name in ("MemGov", "ForgetMeNot", "LongMemEval"):
            paper = next(p for p in self.papers if p["name"] == name)
            field = "arxiv_url" if name == "LongMemEval" else "source"
            alt = dict(paper)
            alt[field] = paper[field].replace("https://", "https://www.") + "?ref=alert"
            self.assertEqual(paper_identifiers(paper), paper_identifiers(alt))

    def test_frontier_rationale_without_evidence(self):
        base = dict(self.reference, pool="frontier", added="2026-12-01", note="Measures a new context.",
                    evidence="", condition="", locator="")
        validate([base])
        rendered = render_frontier([base])
        self.assertIn(base["note"], rendered)
        self.assertNotIn("**Observed.**", rendered)

    def test_openreview_title_warning_keeps_distinct_records(self):
        base = self.reference
        candidate = dict(base, name="Submitted work", id="bib:new", bibkey="", aliases=[],
                         title=base["title"] + "s", pool="frontier", added="2026-12-01",
                         source="https://openreview.net/forum?id=another")
        candidate.pop("arxiv_url")
        validate([base, candidate])
        self.assertEqual(list(openreview_matches([base, candidate])), [(candidate["id"], base["id"])])

if __name__ == "__main__":
    unittest.main()
