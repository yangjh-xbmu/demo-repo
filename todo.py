"""用于 GitHub 协作演练的极简任务清单库。"""


def add_task(tasks, title):
    """添加一个任务并返回该任务字典。"""
    task = {"title": title, "done": False}
    tasks.append(task)
    return task


def format_task(index, task):
    """把单个任务格式化为一行文本。"""
    mark = "x" if task.get("done") else " "
    return "{}. [{}] {}".format(index, mark, task["title"])


def list_tasks(tasks):
    """返回所有任务的文本列表，每行一个任务。"""
    return "\n".join(format_task(i, t) for i, t in enumerate(tasks, start=1))
