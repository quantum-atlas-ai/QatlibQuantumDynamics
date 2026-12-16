# 开放系统与控制

[English](README.md) · [规划与台账](https://github.com/quantum-atlas-ai/QatlibQuantumDynamics/issues) · [Apache-2.0](LICENSE) · [NOTICE](NOTICE)

本仓按 [分组清册](workflow/scope.json) 核对 1,031 篇[候选论文](workflow/candidates.csv)。当前准入 0 篇，登记 0 篇，Lean 根尚无领域声明。第 131 批用于总验收。

新增形式化只面向原始研究论文。综述、调查文章、教程、讲义和教科书用于查找原始出处，保留引用和历史记录，不作为新的形式化目标。

C09 的 103 篇已包含在第 118–130 批。第 118 批中的 C09 第 7 篇已有[中央证明 MixedStartQsl18](https://github.com/quantum-atlas-ai/qatlib-metadata/blob/d8d189276c3e11fe328f5908eab90ef652e12d97/metadata/papers/MixedStartQsl18.json)。准入前逐一核查 8 条原文主张与 11 个声明绑定，保留原证明和原件摘要。

| 组号 | 范围 | 候选数 | 批次 |
|---|---|---:|---:|
| C12 | 非马尔可夫动力学和信息回流 | 103 | 1–13 |
| C18 | 连续监测、随机轨迹与反馈 | 103 | 14–26 |
| C15 | 量子最优控制与脉冲设计 | 103 | 27–39 |
| C13 | 自旋玻色环境与纯退相干 | 103 | 40–52 |
| C14 | 动态解耦与噪声滤波 | 103 | 53–65 |
| C16 | 绝热捷径与反绝热驱动 | 103 | 66–78 |
| C17 | 量子 Zeno 与重复测量 | 103 | 79–91 |
| C19 | 量子功统计与涨落关系 | 104 | 92–104 |
| C20 | 量子热机、制冷与电池 | 103 | 105–117 |
| C09 | 量子速度极限 | 103 | 118–130 |

## 论文核读

在仓库根目录用 Python 3.11 或更高版本检查清册。批号保留组内原序，单批最多八篇。下载只接受已经核定版次和摘要的原件。当前[准入清单](workflow/admitted.json)为空，下载命令不会访问网络或保存文件。

```sh
python3 -B scripts/fetch_papers.py --check
python3 -B scripts/fetch_papers.py --list --batch 1
python3 -m venv .paper-tools
. .paper-tools/bin/activate
python -m pip install 'qatlas-cli==0.34.0'
python -B scripts/fetch_papers.py --download .papers --batch 1
```

## 独立构建

使用 Lean 4.35.0。唯一直接依赖是 [Qatlib v2026.12.10](https://github.com/quantum-atlas-ai/qatlib/releases/tag/v2026.12.10)。上游 Metadata v2026.12.10 及模板版本见[基线](workflow/baseline.json)。其他领域仓无需安装。

```sh
python3 -B scripts/check.py lint
python3 -B scripts/check_work_identities.py
python3 -B scripts/export_metadata.py
```

自动检查核对清册、依赖锁和源码绑定。空根没有导入 Qatlib 模块，无需下载其编译缓存。可在[工作流](.github/workflows/verify.yml)手动选择 Lean 检查，验证空根与导入。首次收录前必须启用固定版原件取件、全库构建、lint、普通消费者、公理闭包及真实编译声明导出和逐篇复审。
