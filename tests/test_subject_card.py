import unittest
from unittest.mock import patch

from src.components.subject_card import subject_card


class SubjectCardTests(unittest.TestCase):
    def test_escapes_user_supplied_html(self):
        with patch("src.components.subject_card.st.markdown") as markdown:
            subject_card("<script>alert(1)</script>", "CS101", "A")

        rendered_html = markdown.call_args.args[0]
        self.assertNotIn("<script>", rendered_html)
        self.assertIn("&lt;script&gt;", rendered_html)


if __name__ == "__main__":
    unittest.main()
