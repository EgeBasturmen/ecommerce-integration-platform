from apscheduler.schedulers.background import BackgroundScheduler

from app.workers.jobs.product_sync_job import product_sync_job


scheduler = BackgroundScheduler()


scheduler.add_job(
    product_sync_job,
    trigger="interval",
    seconds=10,
    id="product_sync_job",
)


def start_scheduler() -> None:
    scheduler.start()