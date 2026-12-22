from html.parser import HTMLParser
from pathlib import Path
import unittest

from build import OUT, SITES, build

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.targets = []
        self.headings = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "h1":
            self.headings += 1
        if tag == "a" and "href" in attrs:
            self.targets.append(attrs["href"])
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.targets.append(attrs["href"])

class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        build()

    def test_pages_and_links(self):
        for key, site in SITES.items():
            folder = OUT / key
            for slug in [*site["pages"], "sitemap"]:
                file = folder / f"{slug}.html"
                parser = Links()
                parser.feed(file.read_text(encoding="utf-8"))
                self.assertEqual(parser.headings, 1, str(file))
                for target in parser.targets:
                    target = target.split("#")[0]
                    if not target or ":" in target:  # same page, web, phone or email link
                        continue
                    self.assertTrue((folder / target).is_file(), f"{file}: {target}")

    def test_sitemap_covers_every_page(self):
        for key, site in SITES.items():
            contents = (OUT / key / "sitemap.html").read_text(encoding="utf-8")
            for slug in site["pages"]:
                self.assertIn(f'href="{slug}.html"', contents)

if __name__ == "__main__":
    unittest.main()
