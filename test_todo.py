import unittest

from todo import add_task, format_task, list_tasks


class TodoTest(unittest.TestCase):
    def test_add_task(self):
        tasks = []
        task = add_task(tasks, "写周报")
        self.assertEqual(task, {"title": "写周报", "done": False})
        self.assertEqual(tasks, [task])

    def test_format_task(self):
        self.assertEqual(format_task(1, {"title": "写周报", "done": False}), "1. [ ] 写周报")
        self.assertEqual(format_task(2, {"title": "发邮件", "done": True}), "2. [x] 发邮件")

    def test_list_tasks(self):
        tasks = [
            {"title": "A", "done": False},
            {"title": "B", "done": True},
        ]
        self.assertEqual(list_tasks(tasks), "1. [ ] A\n2. [x] B")


if __name__ == "__main__":
    unittest.main()
