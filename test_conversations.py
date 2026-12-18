
import unittest
from chat_manager import Conversation


class TestConversations(unittest.TestCase):

    def test_separate_conversations(self):

        chat1 = Conversation("user1")
        chat2 = Conversation("user2")

        chat1.add_message("user", "Explain Python")
        chat1.add_message("assistant", "Python is a language")

        chat2.add_message("user", "Explain Java")
        chat2.add_message("assistant", "Java is a language")

        self.assertEqual(
            chat1.get_history()[0]["content"],
            "Explain Python"
        )

        self.assertEqual(
            chat2.get_history()[0]["content"],
            "Explain Java"
        )

    def test_history_limit(self):

        chat = Conversation("test")

        for i in range(8):
            chat.add_message("user", f"Question {i}")
            chat.add_message("assistant", f"Answer {i}")

        self.assertEqual(len(chat.get_history()), 10)
        self.assertEqual(chat.get_turn_count(), 5)

    def test_clear_history(self):

        chat = Conversation("test")
        chat.add_message("user", "Hello")

        chat.clear()

        self.assertEqual(len(chat.get_history()), 0)


if __name__ == "__main__":
    unittest.main()
