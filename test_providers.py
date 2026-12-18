
import unittest
import os
from unittest.mock import patch

from config import (
    validate_provider,
    validate_prompt,
    check_credentials,
    estimate_cost,
    classify_error
)

from providers import get_provider


class TestProviders(unittest.TestCase):

    def test_valid_provider(self):
        self.assertEqual(validate_provider("mock"), "mock")

    def test_unknown_provider(self):
        with self.assertRaises(ValueError):
            validate_provider("unknown")

    def test_blank_prompt(self):
        with self.assertRaises(ValueError):
            validate_prompt(" ")

    def test_oversized_prompt(self):
        with self.assertRaises(ValueError):
            validate_prompt("A" * 2001)

    def test_valid_prompt(self):
        self.assertEqual(validate_prompt("Hello"), "Hello")

    def test_mock_response(self):
        provider = get_provider("mock")
        result = provider.generate("Hello")

        self.assertEqual(result["status"], "success")

    def test_missing_openai_key(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(ValueError):
                check_credentials("openai")

    def test_cost_zero(self):
        self.assertEqual(estimate_cost(0, 0), 0)

    def test_negative_cost(self):
        with self.assertRaises(ValueError):
            estimate_cost(-1, 10)

    def test_401_error(self):
        self.assertIn("Authentication", classify_error(401))

    def test_429_error(self):
        self.assertIn("Rate limit", classify_error(429))

    def test_503_error(self):
        self.assertIn("unavailable", classify_error(503))


if __name__ == "__main__":
    unittest.main()
