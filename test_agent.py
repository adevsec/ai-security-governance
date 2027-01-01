"""Offline mock tests of reconstructed application mechanics only."""
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import agent


class ReferenceTests(unittest.TestCase):
    @patch("agent.urllib.request.urlopen")
    def test_request_and_draft(self, mock_open):
        mock_open.return_value = io.BytesIO(b'{"response":"Example draft"}')
        result = agent.generate_draft("Synthetic input")
        request = mock_open.call_args.args[0]
        payload = json.loads(request.data)
        self.assertEqual(request.full_url, agent.ENDPOINT)
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(payload["model"], agent.MODEL)
        self.assertIn("Synthetic input", payload["prompt"])
        self.assertFalse(payload["stream"])
        self.assertEqual(result, agent.DRAFT + "\n\nExample draft")

    @patch("agent.urllib.request.urlopen")
    def test_file_output(self, mock_open):
        mock_open.return_value = io.BytesIO(b'{"response":"Example draft"}')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "evidence").mkdir()
            (root / "evidence" / "audit.txt").write_text("Synthetic input")
            draft = agent.run(root)
            self.assertEqual((root / "reports" / "findings.txt").read_text(), draft)
            self.assertTrue(draft.startswith(agent.DRAFT))

    @patch("agent.urllib.request.urlopen")
    def test_invalid_response(self, mock_open):
        mock_open.return_value = io.BytesIO(b'{"response":null}')
        with self.assertRaises(ValueError):
            agent.generate_draft("Synthetic input")


if __name__ == "__main__":
    unittest.main()
