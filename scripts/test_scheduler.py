import time

from app.workers.scheduler import (
    start_scheduler,
)


def main() -> None:
    start_scheduler()

    print("Scheduler started")

    while True:
        time.sleep(1)


if __name__ == "__main__":
    main()