from __future__ import annotations

import time
import schedule
from typing import Callable


def run_schedule(task: Callable[[], None], interval_minutes: int = 60) -> None:
    """Run a task repeatedly on a fixed schedule."""
    schedule.every(interval_minutes).minutes.do(task)
    print(f"Scheduled report task every {interval_minutes} minutes.")

    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("Scheduler stopped by user.")
