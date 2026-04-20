import unittest
from src.chatbot.core.tutor import Tutor

class TestTutor(unittest.TestCase):

    def setUp(self):
        self.tutor = Tutor()

    def test_start_session(self):
        session = self.tutor.start_session()
        self.assertIsNotNone(session)
        self.assertTrue(session.is_active)

    def test_provide_feedback(self):
        feedback = self.tutor.provide_feedback("你好")
        self.assertIn("很好", feedback)

    def test_get_lesson_plan(self):
        lesson_plan = self.tutor.get_lesson_plan()
        self.assertIsInstance(lesson_plan, list)
        self.assertGreater(len(lesson_plan), 0)

if __name__ == '__main__':
    unittest.main()