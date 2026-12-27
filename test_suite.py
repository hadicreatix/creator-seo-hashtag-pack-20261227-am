import unittest
from seo_pack import build_seo_bundle


class TestSeoPack(unittest.TestCase):
    def test_bundle(self):
        out = build_seo_bundle("Dark Psychology Story", ["Story Lessons", "story lessons", "Bangla Moral"])
        self.assertEqual(len(out["tags"]), 2)
        self.assertIn("#StoryLessons", out["hashtags"])


if __name__ == "__main__":
    unittest.main()
