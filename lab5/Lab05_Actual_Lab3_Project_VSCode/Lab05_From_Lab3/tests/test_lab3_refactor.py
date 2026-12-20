"""Unit tests for the refactored Lab 3 modules."""
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1] / "after"
sys.path.insert(0, str(PROJECT_ROOT))

from task1 import parse_markdown_headers
from review import Review
from sales_data import SalesData
from auth_service import AuthService
from notification import Notification


class Lab05Tests(unittest.TestCase):
    def test_markdown_level_one_heading(self):
        self.assertEqual(parse_markdown_headers("# Main Title"),
                         "MAIN TITLE\n==========")

    def test_markdown_level_two_heading(self):
        self.assertEqual(parse_markdown_headers("## Subsection"),
                         "Subsection\n----------")

    def test_markdown_regular_text_is_preserved(self):
        self.assertEqual(parse_markdown_headers("Normal text\n### H3"),
                         "Normal text\n### H3")

    def test_review_sentiment(self):
        self.assertEqual(Review(1, 1, 1, 5, "Good").get_sentiment(),
                         "Positive review")
        self.assertEqual(Review(2, 1, 1, 3, "Okay").get_sentiment(),
                         "Neutral review")
        self.assertEqual(Review(3, 1, 1, 1, "Bad").get_sentiment(),
                         "Negative review")

    def test_sales_prediction(self):
        sales = SalesData(1, 1, "2026-10-11", 100, 50000)
        self.assertEqual(sales.predict_future_sales(), 105)

    def test_authentication_token_lifecycle(self):
        auth = AuthService(1)
        token = auth.generate_token()
        self.assertTrue(auth.validate_token(token))
        auth.logout()
        self.assertFalse(auth.validate_token(token))

    def test_notification_mark_as_read(self):
        notification = Notification(1, 1, "Alert", "Sales")
        notification.mark_as_read()
        self.assertTrue(notification.is_read)


if __name__ == "__main__":
    unittest.main()
