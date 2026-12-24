#!/usr/bin/env python3
"""Print the 2-hourly ETP reading report reminder text.

ETP operators send a plant reading report (chemical consumption,
DMF/ACF/UF/RO readings, tank levels) every two hours. This helper prints
the reminder line with the current time so it can be used from cron,
a chat bot, or a simple loop.
"""

from datetime import datetime


def reminder_text(now=None):
    now = now or datetime.now()
    return ("Reading Report ka time ho gaya — 2 ghante wali ETP report "
            f"bhej dijiye. ({now.strftime('%I:%M %p')})")


if __name__ == "__main__":
    print(reminder_text())
