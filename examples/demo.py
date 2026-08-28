#!/usr/bin/env python3
"""
Pomodoro Timer - Usage Examples
================================

This script demonstrates how to use the PomodoroTimer class from main.py
programmatically (not via the command line).

Run it with:

    python examples/demo.py

Note: The demo uses very short durations (2 seconds per phase) so you can
see the full cycle quickly without waiting 25 minutes!

The examples cover:
    1. A quick demo session (tiny durations for fast testing)
    2. How to run a custom Pomodoro session programmatically
    3. How to read and display statistics
"""

import os
import sys

# Make sure we can import main.py from the parent directory.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from main import (
    PomodoroTimer,
    print_stats,
    load_stats,
    today_str,
)


def demo_quick_session():
    """Example 1: A very fast demo session (2-second phases).

    This lets you see the full work/break/notification cycle in under
    10 seconds — perfect for verifying everything works.
    """
    print("=" * 60)
    print("  EXAMPLE 1: Quick Demo Session (2-second phases)")
    print("=" * 60)
    print()

    timer = PomodoroTimer(
        work_minutes=0,        # We set seconds via a trick below.
        break_minutes=0,
        long_break_minutes=0,
        rounds=2,
        sound=True,
        long_break_interval=2,
    )
    # Override the minute values with a tiny duration for demo purposes.
    # In real usage you would set work_minutes=25, break_minutes=5, etc.
    timer.work_minutes = 1        # 1 minute -> we hack to 2 seconds below
    timer.break_minutes = 1
    timer.long_break_minutes = 1

    # Monkey-patch the countdown to use 2 seconds per phase for the demo.
    # NOTE: This is only for demonstration. In real code, just call
    # timer.start() with real minute durations.
    import main as main_module

    original_countdown = main_module.countdown

    def quick_countdown(label, total_seconds, color, sound_enabled=True):
        original_countdown(label, 2, color, sound_enabled)  # 2-second phases

    main_module.countdown = quick_countdown

    try:
        timer.start()
    finally:
        main_module.countdown = original_countdown


def demo_custom_session():
    """Example 2: Show how to configure a custom real session."""
    print()
    print("=" * 60)
    print("  EXAMPLE 2: Custom Session Configuration (not run)")
    print("=" * 60)
    print()

    timer = PomodoroTimer(
        work_minutes=50,          # 50-minute deep work
        break_minutes=10,         # 10-minute break
        long_break_minutes=30,    # 30-minute long break
        rounds=6,                 # 6 rounds
        sound=True,
        long_break_interval=3,    # Long break every 3 work sessions
    )
    print("Configured a session with:")
    print(f"  Work duration      : {timer.work_minutes} min")
    print(f"  Break duration     : {timer.break_minutes} min")
    print(f"  Long break duration: {timer.long_break_minutes} min")
    print(f"  Rounds             : {timer.rounds}")
    print(f"  Long break every   : {timer.long_break_interval} rounds")
    print()
    print("To actually run this session, call:")
    print("  timer.start()")
    print()
    print("Or from the command line:")
    print("  python main.py start --work 50 --break 10 "
          "--long-break 30 --rounds 6 --long-break-interval 3")


def demo_stats():
    """Example 3: Read and display statistics programmatically."""
    print()
    print("=" * 60)
    print("  EXAMPLE 3: Reading Statistics")
    print("=" * 60)
    print()

    stats = load_stats()
    today = today_str()
    today_entry = stats.get(today, {"completed": 0, "total_minutes": 0})
    today_count = today_entry.get("completed", 0)
    today_minutes = today_entry.get("total_minutes", 0)

    print(f"Today ({today}) you completed {today_count} Pomodoro(s),")
    print(f"totaling {today_minutes} minutes of focused work.")

    all_time = sum(
        v.get("completed", 0) for v in stats.values() if isinstance(v, dict)
    )
    print(f"All-time completed Pomodoros: {all_time}")
    print()
    print("Full stats output:")
    print_stats()


def main():
    """Run all three demos in sequence."""
    demo_quick_session()
    demo_custom_session()
    demo_stats()

    print("=" * 60)
    print("  Demo complete!")
    print("=" * 60)
    print()
    print("To start a real Pomodoro session from the command line:")
    print("  python main.py start")
    print()
    print("To see your statistics:")
    print("  python main.py stats")


if __name__ == "__main__":
    main()
