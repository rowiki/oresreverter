import unittest
from unittest.mock import Mock, patch

from oresreverter.userwarn import RevertedUser, place_report


class ReportPlacementTests(unittest.TestCase):
	@patch("oresreverter.userwarn.pywikibot")
	def test_report_appends_by_default(self, wiki):
		user = RevertedUser("Example", Mock())
		page = wiki.Page.return_value
		page.exists.return_value = True
		page.get.return_value = "== Topic ==\nText"
		user.report()
		message = user.block_message.format(user=user.username)
		page.put.assert_called_once_with(
			"== Topic ==\nText\n" + message,
			summary=user.block_description.format(user=user.username), bot=False
		)

	def test_top(self):
		text = "{{Header}}\n== Topic =="
		self.assertEqual(place_report(text, "Report", "top"), "Report\n" + text)

	def test_before_first_section_preserves_lead_and_repeated_headings(self):
		lead = "{{Header}}\n<!--\n== Example ==\n-->\n<nowiki>\n== Example ==\n</nowiki>\n"
		sections = "=== Topic ===\nText\n=== Topic ===\n"
		self.assertEqual(
			place_report(lead + sections, "Report", "before_first_section"),
			lead + "Report\n" + sections
		)

	def test_before_first_section_without_headings_appends_once(self):
		text = "{{Sfârșit tabel căsuțe}}\n" * 2
		self.assertEqual(place_report(text, "Report", "before_first_section"), text + "Report")

	def test_empty_page(self):
		for placement in ("bottom", "top", "before_first_section"):
			with self.subTest(placement=placement):
				self.assertEqual(place_report("", "Report", placement), "Report")
