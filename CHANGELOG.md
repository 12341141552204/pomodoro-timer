# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

_No unreleased changes yet._

---

## [1.0.0] - 2026-08-29

### Added

- Initial release of the command-line Pomodoro Timer.
- `start` command to begin a Pomodoro session with customizable:
  - Work duration (`--work`, default 25 min)
  - Short break duration (`--break`, default 5 min)
  - Long break duration (`--long-break`, default 15 min)
  - Number of rounds (`--rounds`, default 4)
  - Long break interval (`--long-break-interval`, default 4)
  - Sound alert toggle (`--no-sound`)
- `stats` command to display daily and all-time Pomodoro statistics.
- In-terminal countdown display with live progress bar.
- ANSI color-coded output for work, break, and summary phases.
- Sound alerts via `winsound` on Windows; terminal bell fallback elsewhere.
- Persistent statistics saved to `pomodoro_stats.json`.
- Graceful `Ctrl+C` interruption handling.
- `--version` / `-V` flag to print the version number.
- Comprehensive `--help` output with usage examples.
- MIT License.
- Contributing guide, issue templates, and pull request template.

### Technical

- Built entirely with the Python standard library:
  `time`, `threading`, `argparse`, `json`, `os`, `datetime`, `sys`.
- Zero third-party dependencies.
- Compatible with Python 3.8+.
- Works on Windows, Linux, and macOS.

[Unreleased]: https://github.com/JingJingZ/pomodoro-timer/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/JingJingZ/pomodoro-timer/releases/tag/v1.0.0
