import unittest

from build import site


class SiteRegistry(unittest.TestCase):
    def test_twenty_one_services_unique_slugs(self):
        self.assertEqual(len(site.AUTHORITY_SERVICES), 11)
        self.assertEqual(len(site.ENGINEERING_SERVICES), 10)
        slugs = [s["slug"] for s in site.ALL_SERVICES]
        self.assertEqual(len(slugs), 21)
        self.assertEqual(len(slugs), len(set(slugs)), "slugs must be unique")
        for s in site.ALL_SERVICES:
            for key in ("slug", "title", "blurb", "illustration", "icon", "href"):
                self.assertIn(key, s, f"{s.get('slug')} missing {key}")
        for s in site.ENGINEERING_SERVICES:
            self.assertTrue(s["href"].endswith(".html"), s["href"])
        for s in site.AUTHORITY_SERVICES:
            self.assertEqual(s["href"], f"services.html#{s['slug']}")

    def test_authority_anchor_slugs_preserved(self):
        slugs = {s["slug"] for s in site.AUTHORITY_SERVICES}
        self.assertTrue({"municipality", "civil-defense", "environmental", "traffic", "utilities", "noc"} <= slugs)

    def test_contact_facts(self):
        self.assertEqual(site.CONTACT["phone"], "+971 2 546 4741")
        self.assertEqual(site.CONTACT["phone_tel"], "+97125464741")
        self.assertEqual(site.CONTACT["mobile"], "+971 50 351 2542")
        self.assertEqual(site.CONTACT["mobile_tel"], "+971503512542")
        self.assertEqual(site.CONTACT["whatsapp_digits"], "971503512542")
        self.assertEqual(site.CONTACT["email"], "info@alainapproval.com")
        self.assertEqual(site.CONTACT["hours"], "Monday – Friday, 8:00 AM – 6:00 PM")
        self.assertEqual([o["city"] for o in site.OFFICES], ["Abu Dhabi", "Dubai", "Sharjah"])
        self.assertEqual(site.OFFICES[0]["lines"][0], "Office 1303 - 1304, 13th Floor")
        self.assertEqual(len(site.NETWORK), 10)
        self.assertEqual([n for n, _ in site.NAV], ["Home", "About", "Services", "Insights", "Contact"])

    def test_service_lookup(self):
        self.assertEqual(site.service("noc")["title"], "NOC Services")
        self.assertEqual(site.service("villa-design")["href"], "villa-design.html")
        with self.assertRaises(KeyError):
            site.service("does-not-exist")


if __name__ == "__main__":
    unittest.main()
