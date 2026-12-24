# 协作演练指南

目标：两人通过 Issue → 分支 → PR → 评审 → 解决冲突 → 合并，完成两个互相影响的功能。

## 角色

- 维护者：`yangjh-xbmu`（仓库所有者）
- 协作者：`qiao0922qiao`

## 任务分配

| Issue | 负责人 | 分支 | 功能 |
| --- | --- | --- | --- |
| #1 任务优先级与筛选 | qiao0922qiao | feat/priority | 优先级、按优先级筛选 |
| #2 完成标记与统计 | yangjh-xbmu | feat/completion | 完成任务、统计、隐藏已完成 |

## 铁律

1. 不直接向 `main` 推送，所有改动走 PR。
2. 一个 Issue 对应一个分支、一个 PR。
3. PR 必须由另一个人评审并 Approve，CI `test` 必须通过。
4. 评审时至少留下一条评论（问题或建议），不能只点 Approve。
5. 合并使用 `Squash and merge`。
6. 合并顺序：先合 #1（qiao0922qiao），再合 #2（yangjh-xbmu）；#2 需要解决冲突并重新评审。

> 注意：本项目需兼容 Python 3.5，请使用 `.format()` 拼接字符串，不要使用 f-string、类型注解等 3.6+ 语法。

## 0. 准备（两人各自执行）

```bash
git clone https://github.com/yangjh-xbmu/demo-repo.git
cd demo-repo
git config user.name "你的 GitHub 用户名"
git config user.email "你的 GitHub 邮箱"
python -m unittest discover -v
```

## 1. qiao0922qiao：完成 Issue #1

```bash
git checkout main
git pull origin main
git checkout -b feat/priority
```

按 Issue #1 的要求修改 `todo.py` 和 `test_todo.py`，本地测试通过后：

```bash
python -m unittest discover -v
git add todo.py test_todo.py
git commit -m "feat: add task priority and filtering"
git push -u origin feat/priority
```

在 GitHub 上新建 PR：base 选 `main`，compare 选 `feat/priority`，标题 `feat: 任务优先级与筛选`，正文写 `Closes #1`，Reviewers 选 `yangjh-xbmu`。

## 2. yangjh-xbmu：完成 Issue #2

```bash
git checkout main
git pull origin main
git checkout -b feat/completion
```

按 Issue #2 的要求修改 `todo.py` 和 `test_todo.py`，本地测试通过后：

```bash
python -m unittest discover -v
git add todo.py test_todo.py
git commit -m "feat: add completion flag and stats"
git push -u origin feat/completion
```

在 GitHub 上新建 PR：base `main`，compare `feat/completion`，标题 `feat: 完成标记与统计`，正文写 `Closes #2`，Reviewers 选 `qiao0922qiao`。

## 3. 互相评审

- `yangjh-xbmu` 评审 qiao0922qiao 的 PR：在 Files changed 中留一条评论，然后 Approve。
- `qiao0922qiao` 评审 yangjh-xbmu 的 PR：同样留一条评论，然后 Approve（可先 Approve，冲突解决后需要再次 Approve）。

## 4. 合并第一个 PR

等 CI `test` 变绿且已有 1 个 Approve 后，由 `yangjh-xbmu` 点击 `Squash and merge` 合并 qiao0922qiao 的 PR。

## 5. yangjh-xbmu 解决冲突并更新 PR

合并后，`feat/completion` 与新的 `main` 会冲突（`list_tasks` 和测试文件）。在本地执行：

```bash
git checkout feat/completion
git fetch origin
git merge origin/main
```

编辑冲突文件，原则：**两个功能都要保留**：

- `add_task` 同时支持 `priority` 参数和 `"priority"` 字段；
- `format_task` 保留优先级前缀（high 加 `! `，low 加 `- `）；
- `list_tasks(tasks, priority=None, include_done=True)` 同时支持按优先级筛选和隐藏已完成任务，筛选后再从 1 重新编号；
- 测试同时保留两边的测试，并修正旧测试的期望值。

解决后：

```bash
python -m unittest discover -v
git add todo.py test_todo.py
git commit -m "merge: sync main and resolve conflicts"
git push
```

推送后之前的 Approve 会失效，需要在 PR 页面重新请求 `qiao0922qiao` 评审；她重新检查并 Approve。

## 6. 合并第二个 PR

CI 通过、新 Approve 到位且分支与 `main` 同步后，`Squash and merge` 合并 PR。

## 7. 验收

```bash
git checkout main
git pull origin main
python -m unittest discover -v
gh issue list --state all
gh pr list --state all
```

两个 Issue 应自动关闭，`main` 上同时具备优先级筛选和完成统计能力。
