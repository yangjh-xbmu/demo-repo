"""用于 GitHub 协作演练的极简任务清单库。"""

PRIORITIES = ("low", "normal", "high")


def add_task(tasks, title, priority="normal"):
    """添加一个任务并返回该任务字典。"""
    if priority not in PRIORITIES:
        raise ValueError("Unsupported priority: {}".format(priority))
    task = {"title": title, "done": False, "priority": priority}
    tasks.append(task)
    return task


def format_task(index, task):
    """把单个任务格式化为一行文本。"""
    mark = "x" if task.get("done") else " "
    prefix = ""
    priority = task.get("priority", "normal")
    if priority == "high":
        prefix = "! "
    elif priority == "low":
        prefix = "- "
    return "{}. [{}] {}{}".format(index, mark, prefix, task["title"])


def list_tasks(tasks, priority=None):
    """返回任务的文本列表，每行一个任务，可按优先级筛选并重新编号。"""
    if priority is not None:
        if priority not in PRIORITIES:
            raise ValueError("Unsupported priority: {}".format(priority))
        tasks = [t for t in tasks if t.get("priority", "normal") == priority]
    return "\n".join(format_task(i, t) for i, t in enumerate(tasks, start=1))
