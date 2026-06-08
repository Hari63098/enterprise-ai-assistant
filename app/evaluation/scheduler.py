from apscheduler.schedulers.blocking import BlockingScheduler

from app.evaluation.evaluation_service import run_daily_evaluation

scheduler = BlockingScheduler()

scheduler.add_job(
    run_daily_evaluation,
    "cron",
    hour=2
)

scheduler.start()