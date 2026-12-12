from pathlib import Path
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]


class LessonScriptTests(unittest.TestCase):
    def run_script(self, filename, input_text):
        return subprocess.run(
            [sys.executable, str(ROOT / filename)],
            cwd=ROOT,
            input=input_text,
            capture_output=True,
            text=True,
            check=True,
            timeout=10,
        ).stdout

    def test_all_chatbot_lessons_exit_cleanly(self):
        cases = (
            ("00-chatbot.py", "hello\nbye\n", "Bot: Goodbye!"),
            (
                "00.1-schatbot.py",
                "Alex\nnot-a-number\n-3\n20\nSurat\n",
                "Bot: You are 20 years old.",
            ),
            ("00.2-chatbot.py", "PIZZA\nQUIT\n", "Food Suggestion Chatbot!"),
            (
                "00.3-chatbot.py",
                "1\nAlex\nnot-a-number\n2\n3\n",
                "Please enter a whole-number amount.",
            ),
            (
                "00.4-chatbot.py",
                "Alex\nmaybe\nYES\nno\nyes\n",
                "Please answer yes or no.",
            ),
            ("01-chatbot.py", "hello\nbye\n", "Bot: Goodbye!"),
            (
                "01.1-chatbot.py",
                "Alex\nhappy\n20\nblue\npizza\nreading\nyes\nengineer\nyes\n",
                "Bot: Goodbye!",
            ),
            ("01.2-chatbot.py", "shirt\nbye\n", "Rs. 500"),
            ("01.3-chatbot.py", "Hello\nExit\n", "Bot: Goodbye!"),
        )
        for filename, user_input, expected in cases:
            with self.subTest(script=filename):
                self.assertIn(expected, self.run_script(filename, user_input))

    def test_banner_is_valid_svg(self):
        ET.parse(ROOT / "assets" / "banner.svg")

    def test_customer_menu_rejects_negative_amounts(self):
        output = self.run_script(
            "00.3-chatbot.py",
            "1\nAlex\n-5\n3\n",
        )
        self.assertIn("Shopping amount cannot be negative.", output)
        self.assertNotIn("New Customer Added Successfully!", output)


if __name__ == "__main__":
    unittest.main()
