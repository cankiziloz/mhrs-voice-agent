import io
import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))

import llm


class TestLLM(unittest.TestCase):
    @patch("llm.urlopen")
    def test_sends_user_message_and_returns_answer(self, mock_urlopen):
        response = io.BytesIO(json.dumps({"message": {"content": "Merhaba!"}}).encode())
        mock_urlopen.return_value.__enter__.return_value = response

        answer = llm.get_response("Selam")

        request = mock_urlopen.call_args.args[0]
        body = json.loads(request.data)
        self.assertEqual(body["messages"][-1]["content"], "Selam")
        self.assertFalse(body["stream"])
        self.assertEqual(answer, "Merhaba!")

    @patch("llm.urlopen", side_effect=URLError("bağlantı yok"))
    def test_connection_error_is_reported_to_caller(self, mock_urlopen):
        with self.assertRaises(URLError):
            llm.get_response("Selam")


if __name__ == "__main__":
    unittest.main()
