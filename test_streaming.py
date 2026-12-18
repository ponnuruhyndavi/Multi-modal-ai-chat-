
import unittest
import asyncio

from streaming import (
    generate_chunks,
    interrupted_chunks,
    collect_stream
)


class TestStreaming(unittest.TestCase):

    def test_three_chunks(self):

        async def run_test():
            result = ""

            async for chunk in generate_chunks():
                result += chunk

            return result

        result = asyncio.run(run_test())

        self.assertEqual(result, "Hello how are you?")

    def test_successful_stream(self):

        result = asyncio.run(collect_stream())

        self.assertEqual(result["status"], "success")

    def test_interrupted_stream(self):

        result = asyncio.run(
            collect_stream(interrupted_chunks())
        )

        self.assertEqual(result["status"], "interrupted")

        self.assertIn("First part", result["text"])


if __name__ == "__main__":
    unittest.main()
