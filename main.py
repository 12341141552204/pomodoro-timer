#!/usr/bin/env python3
"""
Pomodoro Timer - A command-line Pomodoro timer built with pure Python.

Uses only the Python standard library (time, threading, argparse, json, os,
datetime, sys) with no third-party dependencies.

The Pomodoro Technique:
    1. Choose a task to work on.
    2. Set a timer (traditionally 25 minutes) -- this is one "Pomodoro".
    3. Work on the task until the timer rings.
    4. Take a short break (traditionally 5 minutes).
    5. After 4 Pomodoros, take a longer break.

Usage:
    python main.py start
    python main.py start --work 30 --break 5 --rounds 4
    python main.py start --no-sound
    python main.py stats
    python main.py start --long-break 20 --rounds 4
"""

import argparse
import datetime
import json
import os
import sys
import threading
import time

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

DEFAULT_WORK_MINUTES = 25
DEFAULT_BREAK_MINUTES = 5
DEFAULT_LONG_BREAK_MINUTES = 15
DEFAULT_ROUNDS = 4

# Default long-break interval: after every N rounds a long break is used.
DEFAULT_LONG_BREAK_INTERVAL = 4

STATS_FILE = "pomodoro_stats.json"

# BEEP_FREQUENCY / duration only used for the optional sound alert on Windows.
BEEP_FREQUENCY = 880  # Hz (A5)
BEEP_DURATION = 900   # milliseconds

# ANSI color codes for nicer terminal output.
COLOR_RESET = "\033[0m"
COLOR_RED = "\033[31m"
COLOR_GREEN = "\033[32m"
COLOR_YELLOW = "\033[33m"
COLOR_CYAN = "\033[36m"
COLOR_BOLD = "\033[1m"
COLOR_DIM = "\033[2m"


# ---------------------------------------------------------------------------
# Statistics helpers
# ---------------------------------------------------------------------------

def _stats_path():
    """Return the absolute path to the stats file next to this script."""
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), STATS_FILE)


def load_stats():
    """Load persisted statistics from disk. Return an empty dict on failure."""
    path = _stats_path()
    if not os.path.exists(path):
        return {}
    try:
        with open(path, "r", encoding="utf-8") as fh:
            return json.load(fh)
    except (json.JSONDecodeError, OSError):
        return {}


def save_stats(stats):
    """Persist *stats* to disk, creating the file if needed."""
    path = _stats_path()
    try:
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(stats, fh, indent=2, ensure_ascii=False)
    except OSError as exc:
        print(f"{COLOR_YELLOW}[warn] Could not save stats: {exc}{COLOR_RESET}")


def today_str():
    """Return today's date as a ``YYYY-MM-DD`` string (local time)."""
    return datetime.date.today().isoformat()


def increment_completed(count_field="completed", subject=None):
    """Increment today's completed-Pomodoro count by one."""
    stats = load_stats()
    day = today_str()
    day_entry = stats.setdefault(day, {"completed": 0, "total_minutes": 0})
    day_entry["completed"] = day_entry.get("completed", 0) + 1
    day_entry["total_minutes"] = day_entry.get("total_minutes", 0) + 0
    if subject:
        subjects = day_entry.setdefault("subjects", {})
        subj_entry = subjects.setdefault(subject, {"completed": 0, "minutes": 0})
        subj_entry["completed"] = subj_entry.get("completed", 0) + 1
    save_stats(stats)
    return day_entry["completed"]


def add_minutes(minutes, subject=None):
    """Add *minutes* of focused work to today's stats."""
    stats = load_stats()
    day = today_str()
    day_entry = stats.setdefault(day, {"completed": 0, "total_minutes": 0})
    day_entry["total_minutes"] = day_entry.get("total_minutes", 0) + minutes
    if subject:
        subjects = day_entry.setdefault("subjects", {})
        subj_entry = subjects.setdefault(subject, {"completed": 0, "minutes": 0})
        subj_entry["minutes"] = subj_entry.get("minutes", 0) + minutes
    save_stats(stats)


def print_stats():
    """Print a summary of today's (and all-time) Pomodoro statistics."""
    stats = load_stats()
    today = today_str()
    today_entry = stats.get(today, {"completed": 0, "total_minutes": 0})
    today_count = today_entry.get("completed", 0)
    today_minutes = today_entry.get("total_minutes", 0)

    all_time_count = sum(
        v.get("completed", 0) for v in stats.values() if isinstance(v, dict)
    )
    all_time_minutes = sum(
        v.get("total_minutes", 0) for v in stats.values() if isinstance(v, dict)
    )

    print(f"\n{COLOR_BOLD}Pomodoro Statistics{COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 40}{COLOR_RESET}")
    print(f"  Today's date      : {today}")
    print(f"  Today's pomodoros : {COLOR_GREEN}{today_count}{COLOR_RESET}")
    print(f"  Today's focus time: {COLOR_GREEN}{today_minutes} min"
          f" ({today_minutes / 60:.1f} h){COLOR_RESET}")
    print(f"  All-time pomodoros: {COLOR_YELLOW}{all_time_count}{COLOR_RESET}")
    print(f"  All-time focus    : {COLOR_YELLOW}{all_time_minutes} min"
          f" ({all_time_minutes / 60:.1f} h){COLOR_RESET}")

    today_subjects = today_entry.get("subjects", {})
    if today_subjects:
        print(f"{COLOR_CYAN}{'─' * 40}{COLOR_RESET}")
        print(f"  {COLOR_BOLD}今日科目分布{COLOR_RESET}")
        for subj, data in today_subjects.items():
            subj_min = data.get("minutes", 0)
            subj_count = data.get("completed", 0)
            pct = (subj_min / today_minutes * 100) if today_minutes else 0
            print(f"    {subj:8s}: {subj_count} 个番茄, "
                  f"{subj_min} min ({pct:.0f}%)")

    print(f"{COLOR_CYAN}{'─' * 40}{COLOR_RESET}\n")


# ---------------------------------------------------------------------------
# Sound / notification helpers
# ---------------------------------------------------------------------------

def play_sound(enabled=True):
    """Play a short beep. Uses winsound on Windows; bell character elsewhere."""
    if not enabled:
        return
    try:
        import winsound  # Windows only, part of the stdlib.
        winsound.Beep(BEEP_FREQUENCY, BEEP_DURATION)
    except Exception:
        # Fallback: print the terminal bell.
        sys.stdout.write("\a")
        sys.stdout.flush()


def notify(message, sound_enabled=True):
    """Print a highlighted *message* and optionally play a sound."""
    bar = "=" * 50
    print(f"\n{COLOR_BOLD}{COLOR_GREEN}{bar}{COLOR_RESET}")
    print(f"{COLOR_BOLD}{COLOR_GREEN}  {message}{COLOR_RESET}")
    print(f"{COLOR_BOLD}{COLOR_GREEN}{bar}{COLOR_RESET}\n")
    play_sound(sound_enabled)


# ---------------------------------------------------------------------------
# Countdown display
# ---------------------------------------------------------------------------

def format_time(seconds):
    """Format *seconds* as ``MM:SS``."""
    minutes, secs = divmod(int(seconds), 60)
    return f"{minutes:02d}:{secs:02d}"


def render_progressbar(elapsed, total, width=30):
    """Return a textual progress bar string for *elapsed*/*total* seconds."""
    ratio = max(0.0, min(1.0, elapsed / total)) if total else 0.0
    filled = int(ratio * width)
    bar = "#" * filled + "-" * (width - filled)
    percent = int(ratio * 100)
    return f"[{bar}] {percent:3d}%"


def countdown(label, total_seconds, color, sound_enabled=True):
    """Block for *total_seconds*, refreshing a single in-place countdown line.

    *label* is shown before the timer (e.g. "WORK" or "BREAK").
    *color* is an ANSI color code used for the timer text.
    """
    start = time.time()
    end = start + total_seconds
    while True:
        now = time.time()
        remaining = end - now
        if remaining <= 0:
            break
        elapsed = total_seconds - remaining
        bar = render_progressbar(elapsed, total_seconds)
        timer = format_time(remaining)
        # \r returns the cursor to the start of the line for in-place refresh.
        sys.stdout.write(
            f"\r{COLOR_BOLD}{color}{label}{COLOR_RESET} "
            f"{color}{timer}{COLOR_RESET}  "
            f"{COLOR_DIM}{bar}{COLOR_RESET}   "
        )
        sys.stdout.flush()
        time.sleep(1)

    # Clear the countdown line when finished.
    sys.stdout.write("\r" + " " * 80 + "\r")
    sys.stdout.flush()


# ---------------------------------------------------------------------------
# Core Pomodoro engine
# ---------------------------------------------------------------------------

class PomodoroTimer:
    """A single Pomodoro session runner.

    Parameters
    ----------
    work_minutes : int
        Duration of each work interval in minutes.
    break_minutes : int
        Duration of each short break in minutes.
    long_break_minutes : int
        Duration of the long break (after *long_break_interval* rounds).
    rounds : int
        Number of work/break rounds to run.
    sound : bool
        Whether to play a sound alert on completion.
    long_break_interval : int
        Run a long break after every *long_break_interval* work sessions.
    """

    def __init__(
        self,
        work_minutes=DEFAULT_WORK_MINUTES,
        break_minutes=DEFAULT_BREAK_MINUTES,
        long_break_minutes=DEFAULT_LONG_BREAK_MINUTES,
        rounds=DEFAULT_ROUNDS,
        sound=True,
        long_break_interval=DEFAULT_LONG_BREAK_INTERVAL,
        subject=None,
    ):
        self.work_minutes = work_minutes
        self.break_minutes = break_minutes
        self.long_break_minutes = long_break_minutes
        self.rounds = rounds
        self.sound = sound
        self.long_break_interval = max(1, long_break_interval)
        self.subject = subject

        self._stop_event = threading.Event()
        self._thread = None

    # -- public API --------------------------------------------------------

    def start(self):
        """Run the full Pomodoro session, blocking until complete."""
        self._print_banner()
        total_work_seconds = 0
        for i in range(1, self.rounds + 1):
            if self._stop_event.is_set():
                print(f"\n{COLOR_YELLOW}Session interrupted.{COLOR_RESET}")
                break

            # Work interval
            print(f"{COLOR_BOLD}Round {i}/{self.rounds}{COLOR_RESET} "
                  f"- {COLOR_RED}WORK{COLOR_RESET} "
                  f"({self.work_minutes} min)")
            work_seconds = self.work_minutes * 60
            countdown("WORK", work_seconds, COLOR_RED, self.sound)
            total_work_seconds += work_seconds
            notify(f"Work session {i} complete! Time for a break.",
                   self.sound)

            # Record completed pomodoro + focused minutes.
            increment_completed(subject=self.subject)
            add_minutes(self.work_minutes, subject=self.subject)

            if i < self.rounds and not self._stop_event.is_set():
                # Decide short vs. long break.
                if i % self.long_break_interval == 0:
                    break_minutes = self.long_break_minutes
                    break_label = "LONG BREAK"
                    break_color = COLOR_CYAN
                else:
                    break_minutes = self.break_minutes
                    break_label = "BREAK"
                    break_color = COLOR_GREEN

                print(f"{COLOR_BOLD}Round {i}/{self.rounds}{COLOR_RESET} "
                      f"- {break_color}{break_label}{COLOR_RESET} "
                      f"({break_minutes} min)")
                countdown(break_label, break_minutes * 60, break_color,
                           self.sound)
                notify("Break over! Back to work.", self.sound)

        if not self._stop_event.is_set():
            notify("All rounds complete! Great job!", self.sound)
        self._print_summary(total_work_seconds)

    def stop(self):
        """Signal the running session to stop (non-blocking)."""
        self._stop_event.set()

    # -- internal helpers --------------------------------------------------

    def _print_banner(self):
        """Print a session-start banner with the configured parameters."""
        bar = "=" * 50
        print(f"\n{COLOR_BOLD}{COLOR_CYAN}{bar}{COLOR_RESET}")
        print(f"{COLOR_BOLD}{COLOR_CYAN}  POMODORO TIMER{COLOR_RESET}")
        print(f"{COLOR_BOLD}{COLOR_CYAN}{bar}{COLOR_RESET}")
        print(f"  Work duration      : {self.work_minutes} min")
        print(f"  Break duration     : {self.break_minutes} min")
        print(f"  Long break duration: {self.long_break_minutes} min")
        print(f"  Rounds             : {self.rounds}")
        print(f"  Sound alerts       : {'on' if self.sound else 'off'}")
        print(f"  Long break every   : {self.long_break_interval} rounds")
        print(f"{COLOR_BOLD}{COLOR_CYAN}{bar}{COLOR_RESET}")
        print(f"{COLOR_DIM}Press Ctrl+C to stop early.{COLOR_RESET}\n")

    def _print_summary(self, total_work_seconds):
        """Print a summary of the completed session."""
        minutes = total_work_seconds // 60
        bar = "=" * 50
        print(f"\n{COLOR_BOLD}{COLOR_GREEN}{bar}{COLOR_RESET}")
        print(f"{COLOR_BOLD}{COLOR_GREEN}  SESSION SUMMARY{COLOR_RESET}")
        print(f"{COLOR_BOLD}{COLOR_GREEN}{bar}{COLOR_RESET}")
        print(f"  Rounds completed   : {self.rounds}")
        print(f"  Total focus time   : {minutes} min "
              f"({minutes / 60:.1f} h)")
        print_stats()


# ---------------------------------------------------------------------------
# Command handlers
# ---------------------------------------------------------------------------

def cmd_start(args):
    """Handle the ``start`` subcommand."""
    timer = PomodoroTimer(
        work_minutes=args.work,
        break_minutes=args.break_,
        long_break_minutes=args.long_break,
        rounds=args.rounds,
        sound=not args.no_sound,
        long_break_interval=args.long_break_interval,
        subject=getattr(args, "subject", None),
    )
    try:
        timer.start()
    except KeyboardInterrupt:
        print(f"\n\n{COLOR_YELLOW}Pomodoro session stopped by user."
              f"{COLOR_RESET}")
        print_stats()


def cmd_stats(args):
    """Handle the ``stats`` subcommand."""
    print_stats()


def cmd_version(args):
    """Handle the ``--version`` flag."""
    print("Pomodoro Timer v1.0.0")


def cmd_history(args):
    """Handle the ``history`` subcommand - show past study records."""
    stats = load_stats()
    if not stats:
        print("\n  No history yet. Start your first session!")
        return

    sorted_days = sorted(stats.keys(), reverse=True)[:30]

    print(f"\n{COLOR_BOLD}Study History (last {len(sorted_days)} days){COLOR_RESET}")
    print(f"{COLOR_CYAN}{'─' * 50}{COLOR_RESET}")
    print(f"  {'Date':12s} {'Pomodoros':10s} {'Minutes':10s} {'Subjects'}")
    print(f"{COLOR_CYAN}{'─' * 50}{COLOR_RESET}")

    total_count = 0
    total_min = 0
    for day in sorted_days:
        entry = stats[day]
        count = entry.get("completed", 0)
        minutes = entry.get("total_minutes", 0)
        subjects = entry.get("subjects", {})
        subj_str = ", ".join(f"{s}({d['completed']})" for s, d in subjects.items()) if subjects else "-"
        print(f"  {day:12s} {count:10d} {minutes:10d} {subj_str}")
        total_count += count
        total_min += minutes

    print(f"{COLOR_CYAN}{'─' * 50}{COLOR_RESET}")
    print(f"  {'Total':12s} {total_count:10d} {total_min:10d}")
    print(f"  ({total_min / 60:.1f} hours total)\n")


# ---------------------------------------------------------------------------
# Argument parsing
# ---------------------------------------------------------------------------

def build_parser():
    """Build and return the top-level argument parser."""
    parser = argparse.ArgumentParser(
        prog="pomodoro",
        description=(
            "Command-line Pomodoro timer - focus timer, break timer, "
            "session tracking. Built with pure Python (no dependencies)."
        ),
        epilog=(
            "Examples:\n"
            "  python main.py start\n"
            "  python main.py start --work 30 --break 5 --rounds 4\n"
            "  python main.py start --no-sound\n"
            "  python main.py stats\n"
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-V", "--version",
        action="store_true",
        help="Show the version number and exit.",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # --- start ------------------------------------------------------------
    start_parser = subparsers.add_parser(
        "start",
        help="Start a Pomodoro session (work + break cycles).",
        description="Start a Pomodoro session with custom durations.",
    )
    start_parser.add_argument(
        "-w", "--work",
        type=int,
        default=DEFAULT_WORK_MINUTES,
        metavar="MIN",
        help=f"Work duration in minutes (default: {DEFAULT_WORK_MINUTES}).",
    )
    start_parser.add_argument(
        "-b", "--break",
        dest="break_",
        type=int,
        default=DEFAULT_BREAK_MINUTES,
        metavar="MIN",
        help=f"Short break duration in minutes "
             f"(default: {DEFAULT_BREAK_MINUTES}).",
    )
    start_parser.add_argument(
        "--long-break",
        dest="long_break",
        type=int,
        default=DEFAULT_LONG_BREAK_MINUTES,
        metavar="MIN",
        help=f"Long break duration in minutes "
             f"(default: {DEFAULT_LONG_BREAK_MINUTES}).",
    )
    start_parser.add_argument(
        "-r", "--rounds",
        type=int,
        default=DEFAULT_ROUNDS,
        metavar="N",
        help=f"Number of work/break rounds (default: {DEFAULT_ROUNDS}).",
    )
    start_parser.add_argument(
        "--long-break-interval",
        dest="long_break_interval",
        type=int,
        default=DEFAULT_LONG_BREAK_INTERVAL,
        metavar="N",
        help=f"Take a long break after every N work sessions "
             f"(default: {DEFAULT_LONG_BREAK_INTERVAL}).",
    )
    start_parser.add_argument(
        "--no-sound",
        action="store_true",
        help="Disable sound alerts (beeps).",
    )
    start_parser.add_argument(
        "--subject",
        default=None,
        metavar="NAME",
        help="Subject name for tracking (e.g. 英语, 数学, 专业课).",
    )
    start_parser.set_defaults(func=cmd_start)

    # --- stats ------------------------------------------------------------
    stats_parser = subparsers.add_parser(
        "stats",
        help="Show today's and all-time Pomodoro statistics.",
        description="Show how many Pomodoros you have completed.",
    )
    stats_parser.set_defaults(func=cmd_stats)

    # --- history ---------------------------------------------------------
    history_parser = subparsers.add_parser(
        "history",
        help="Show past study records (last 30 days).",
        description="Show daily study history with subject breakdown.",
    )
    history_parser.set_defaults(func=cmd_history)

    return parser


def main(argv=None):
    """Entry point: parse arguments and dispatch to the right handler."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if getattr(args, "version", False):
        cmd_version(args)
        return

    if not getattr(args, "command", None):
        parser.print_help()
        return

    args.func(args)


if __name__ == "__main__":
    main()
