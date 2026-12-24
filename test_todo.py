import unittest

from todo import PRIORITIES, add_task, format_task, list_tasks


class TodoTest(unittest.TestCase):
    def test_priorities(self):
        self.assertEqual(PRIORITIES, ("low", "normal", "high"))

    def test_add_task(self):
        tasks = []
        task = add_task(tasks, "写周报")
        self.assertEqual(task, {"title": "写周报", "done": False, "priority": "normal"})
        self.assertEqual(tasks, [task])

    def test_add_task_with_priority(self):
        tasks = []
        task = add_task(tasks, "交报告", "high")
        self.assertEqual(task, {"title": "交报告", "done": False, "priority": "high"})
        self.assertEqual(tasks, [task])

    def test_add_task_invalid_priority(self):
        tasks = []
        with self.assertRaises(ValueError):
            add_task(tasks, "无效任务", "urgent")
        self.assertEqual(tasks, [])

    def test_format_task(self):
        self.assertEqual(format_task(1, {"title": "写周报", "done": False}), "1. [ ] 写周报")
        self.assertEqual(format_task(2, {"title": "发邮件", "done": True}), "2. [x] 发邮件")

    def test_format_task_with_priority(self):
        self.assertEqual(
            format_task(1, {"title": "交报告", "done": False, "priority": "high"}),
            "1. [ ] ! 交报告",
        )
        self.assertEqual(
            format_task(2, {"title": "整理资料", "done": False, "priority": "low"}),
            "2. [ ] - 整理资料",
        )
        self.assertEqual(
            format_task(3, {"title": "写周报", "done": False, "priority": "normal"}),
            "3. [ ] 写周报",
        )

    def test_list_tasks(self):
        tasks = [
            {"title": "A", "done": False},
            {"title": "B", "done": True},
        ]
        self.assertEqual(list_tasks(tasks), "1. [ ] A\n2. [x] B")

    def test_list_tasks_filter_priority(self):
        tasks = []
        add_task(tasks, "交报告", "high")
        add_task(tasks, "写周报")
        add_task(tasks, "整理资料", "low")
        add_task(tasks, "改 bug", "high")
        self.assertEqual(list_tasks(tasks, "high"), "1. [ ] ! 交报告\n2. [ ] ! 改 bug")
        self.assertEqual(list_tasks(tasks, "low"), "1. [ ] - 整理资料")
        self.assertEqual(list_tasks(tasks, "normal"), "1. [ ] 写周报")

    def test_list_tasks_filter_invalid_priority(self):
        with self.assertRaises(ValueError):
            list_tasks([], "urgent")


if __name__ == "__main__":
    unittest.main()
