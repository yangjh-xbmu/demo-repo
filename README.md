# demo-repo

用于 GitHub 团队协作演练的小项目：一个只依赖 Python 标准库的任务清单（todo）。

## 运行测试

```bash
python -m unittest discover -v
```

## 协作约定

- `main` 分支已开启保护：禁止直接推送，必须通过 PR、至少 1 人 Approve、CI `test` 通过且分支与 `main` 同步后才能合并。
- 完整演练步骤见 [COLLABORATION.md](COLLABORATION.md)。
