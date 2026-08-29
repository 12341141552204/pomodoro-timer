<div align="center">

# ⏰ StudyTimer

### 考研党专用学习计时器 — 番茄工作法 · 科目分类 · 每日统计

A pomodoro timer built for exam preparation: track study time by subject, daily/weekly stats, stay focused.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-green.svg)](https://github.com/12341141552204/pomodoro-timer)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Stars](https://img.shields.io/github/stars/12341141552204/pomodoro-timer)](https://github.com/12341141552204/pomodoro-timer)

</div>

## 🎯 为什么考研党需要这个工具

考研复习一天学几小时英语？数学复习时间够不够？政治什么时候开始？

**StudyTimer 帮你：**
- ⏱️ 番茄工作法计时（25 分钟专注 + 5 分钟休息）
- 📚 按科目记录学习时间（数学/英语/政治/专业课）
- 📊 每日/每周统计，看清各科投入比例
- 🔥 连续学习天数，保持节奏不断

## ✨ 功能特性

| 功能 | 说明 |
|---|---|
| 番茄计时 | 25 分钟专注 + 5 分钟休息循环 |
| 科目分类 | 按科目记录，看清各科投入 |
| 每日统计 | 今天学了多久，几个番茄钟 |
| 历史记录 | 查看过去每天的学习情况 |
| 连续天数 | 连续学习打卡，保持节奏 |

## 📦 安装

```bash
git clone https://github.com/12341141552204/pomodoro-timer.git
# 无需额外依赖
```

## 🚀 使用方法

### 1. 开始学习

```bash
# 开始一个英语番茄钟（25 分钟）
python main.py start --subject "英语"

# 开始一个数学番茄钟
python main.py start --subject "数学"

# 自定义时间（45 分钟长专注）
python main.py start --subject "专业课" --work 45 --break 10
```

### 2. 查看今日统计

```bash
python main.py stats
```

### 3. 查看历史记录

```bash
python main.py history
```

## 📖 命令参考

| 命令 | 用途 |
|---|---|
| `start --subject <科目>` | 开始番茄钟 |
| `start --subject <科目> --work <分钟>` | 自定义专注时间 |
| `stats` | 今日学习统计 |
| `history` | 历史学习记录 |

## 💡 使用场景

| 场景 | 操作 |
|---|---|
| 开始学英语 | `start --subject "英语"` |
| 专业课长专注 | `start --subject "专业课" --work 45` |
| 今天学了什么 | `stats` |
| 本周学了多久 | `history` |

## 🤝 贡献

欢迎提交 Issue 和 PR！请阅读 [贡献指南](CONTRIBUTING.md)。

## 💖 赞助

如果这个工具帮你保持了学习节奏，请考虑赞助：

| 方案 | 月费 | 权益 |
|---|---|---|
| 🥤 随手一杯 | ¥5 | README 署名 + 月度进展 |
| 🚀 催更选手 | ¥15 | 提前体验 + 优先排功能 |
| 👑 金主爸爸 | ¥50 | 功能优先建议 + 项目挂名 |

👉 [爱发电赞助](https://afdian.com/a/JingJingZ)

## 📄 许可证

[MIT License](LICENSE) - 自由使用，欢迎商用
