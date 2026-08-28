# ⏰ Pomodoro Timer

> Command-line Pomodoro timer — focus timer, break timer, session tracking.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![Platform](https://img.shields.io/badge/platform-windows%20%7C%20linux%20%7C%20macos-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Dependencies](https://img.shields.io/badge/dependencies-none-success.svg)

A lightweight, zero-dependency Pomodoro timer that runs entirely in your terminal.
Built with pure Python standard library — no pip installs, no virtualenvs, no fuss.

---

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Output Example](#output-example)
- [The Pomodoro Technique](#the-pomodoro-technique)
- [Configuration](#configuration)
- [Contributing](#contributing)
- [License](#license)
- [Sponsor](#sponsor)

---

## Features

| Feature | Description |
|---|---|
| ⏱️ **Custom Work Duration** | Set any work length in minutes (default: 25 min) |
| ☕ **Custom Break Duration** | Set short and long break lengths (default: 5 / 15 min) |
| 🔁 **Configurable Rounds** | Run as many work/break cycles as you need (default: 4) |
| 📊 **Session Tracking** | Persistent daily and all-time Pomodoro statistics |
| 🔔 **Sound Alerts** | Audible beep when a session completes (toggleable) |
| 🎨 **Colored Output** | ANSI color-coded terminal display |
| 📈 **Progress Bar** | Visual progress indicator during each phase |
| 🚫 **Zero Dependencies** | Pure Python standard library only |

---

## Installation

No installation required — just Python 3.8+.

### Prerequisites

- [Python 3.8](https://www.python.org/downloads/) or newer

### Quick Start

```bash
# Clone the repository
git clone https://github.com/JingJingZ/pomodoro-timer.git
cd pomodoro-timer

# Run immediately — no dependencies to install
python main.py start
```

> **Note:** There is no `requirements.txt` to install. This project uses
> only the Python standard library (`time`, `threading`, `argparse`, `json`,
> `os`, `datetime`, `sys`). On Windows, `winsound` is used for sound alerts.

---

## Usage

### Start a default Pomodoro session (25 min work, 5 min break, 4 rounds)

```bash
python main.py start
```

### Customize work and break durations

```bash
python main.py start --work 30 --break 5 --rounds 4
```

### Disable sound alerts

```bash
python main.py start --no-sound
```

### Use a long break after every 4 work sessions

```bash
python main.py start --long-break 20 --long-break-interval 4 --rounds 8
```

### View today's statistics

```bash
python main.py stats
```

### Short option flags

```bash
python main.py start -w 50 -b 10 -r 6
```

### Full help

```bash
python main.py --help
python main.py start --help
```

---

## Output Example

```
==================================================
  POMODORO TIMER
==================================================
  Work duration      : 25 min
  Break duration     : 5 min
  Long break duration: 15 min
  Rounds             : 4
  Sound alerts       : on
  Long break every   : 4 rounds
==================================================
Press Ctrl+C to stop early.

Round 1/4 - WORK (25 min)
WORK 24:59  [######################-------------]  83%

==================================================
  Work session 1 complete! Time for a break.
==================================================

Round 1/4 - BREAK (5 min)
BREAK 04:59  [############################--]  87%

==================================================
  Break over! Back to work.
==================================================

...

==================================================
  All rounds complete! Great job!
==================================================

==================================================
  SESSION SUMMARY
==================================================
  Rounds completed   : 4
  Total focus time   : 100 min (1.7 h)

----------------------------------------
Pomodoro Statistics
----------------------------------------
  Today's date      : 2026-08-29
  Today's pomodoros : 4
  Today's focus time: 100 min (1.7 h)
  All-time pomodoros: 12
  All-time focus    : 300 min (5.0 h)
----------------------------------------
```

---

## The Pomodoro Technique

The Pomodoro Technique is a time-management method developed by Francesco
Cirillo in the late 1980s. The name comes from the Italian word for
*"tomato"* — Cirillo used a tomato-shaped kitchen timer as a university
student.

### How it works

1. **Pick a task** you want to focus on.
2. **Set a timer** for 25 minutes (one "Pomodoro") and work on the task
   with full concentration.
3. **When the timer rings**, stop working and take a **5-minute short break**
   — stand up, stretch, grab water.
4. **Repeat** steps 2–3. After **4 Pomodoros**, take a **longer break**
   (15–30 minutes) to recharge.
5. **Track** your completed Pomodoros to measure and improve your daily
   focus.

### Why it works

- **Reduces distractions** by committing to short, focused intervals.
- **Prevents burnout** with regular breaks.
- **Builds momentum** through measurable progress.
- **Creates awareness** of how long tasks actually take.

---

## Configuration

All configuration is done via command-line arguments. There is no config
file to edit.

| Flag | Long form | Default | Description |
|---|---|---|---|
| `-w` | `--work` | 25 | Work session duration in minutes |
| `-b` | `--break` | 5 | Short break duration in minutes |
| | `--long-break` | 15 | Long break duration in minutes |
| `-r` | `--rounds` | 4 | Number of work/break cycles |
| | `--long-break-interval` | 4 | Long break after every N work sessions |
| | `--no-sound` | off | Disable sound alerts |

Statistics are saved automatically to `pomodoro_stats.json` in the project
directory.

---

## Contributing

Contributions are welcome! Please read the
[Contributing Guide](CONTRIBUTING.md) for details on how to submit pull
requests, report bugs, and suggest features.

See the [issue templates](.github/ISSUE_TEMPLATE/) and
[pull request template](.github/PULL_REQUEST_TEMPLATE.md) for structured
contributions.

---

## License

This project is licensed under the **MIT License** — see the
[LICENSE](LICENSE) file for full details.

```
Copyright (c) 2026 JingJing
```

---

## Sponsor

If this project helps you, consider sponsoring the author on
[爱发电 (Afdian)](https://afdian.com/a/JingJingZ).

Your support keeps this project alive and ad-free.

<p align="center">
  <a href="https://afdian.com/a/JingJingZ">
    <strong>❤️ Sponsor on Afdian</strong>
  </a>
</p>

<p align="center">
  Made with ☕ and focus. Stay productive!
</p>
