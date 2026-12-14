import json
import sys
import unittest
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1] / "src")
)

from client import (
    build_message,
    encode_message,
    decode_response,
)


class ClientTests(unittest.TestCase):

    def test_message_structure(self):
        message = build_message("alice", "bob", "synthetic")

        self.assertEqual(message["type"], "send")
        self.assertEqual(message["from"], "alice")
        self.assertEqual(message["to"], "bob")
        self.assertEqual(message["body"], "synthetic")

    def test_empty_sender(self):
        with self.assertRaises(ValueError):
            build_message("", "bob", "test")

    def test_empty_recipient(self):
        with self.assertRaises(ValueError):
            build_message("alice", "", "test")

    def test_empty_body(self):
        with self.assertRaises(ValueError):
            build_message("alice", "bob", "")

    def test_json_encoding(self):
        message = build_message("alice", "bob", "teste")

        encoded = encode_message(message)

        self.assertEqual(json.loads(encoded), message)

    def test_message_delimiter(self):
        message = build_message("alice", "bob", "test")

        self.assertTrue(
            encode_message(message).endswith(b"\n")
        )

    def test_success_response(self):
        self.assertEqual(
            decode_response(b'{"type":"ok"}\n'),
            {"type": "ok"},
        )

    def test_error_response(self):
        with self.assertRaises(ValueError):
            decode_response(b'{"type":"error"}\n')

    def test_invalid_json(self):
        with self.assertRaises(ValueError):
            decode_response(b'invalid')

    def test_invalid_response_type(self):
        with self.assertRaises(ValueError):
            decode_response(b'[]')


if __name__ == "__main__":
    unittest.main()
