from apscheduler.schedulers.blocking import BlockingScheduler

from app.evaluation.evaluation_service import run_daily_evaluation
from app.db.models.models import *
scheduler = BlockingScheduler()
from app.evaluation.ragas_evaluator import evaluate_response
from app.db.session.database_connection import get_db
db = next(get_db())
def get_daily_conversations(db:Session):
    db.query(ConversationHistory).order_by(ConversationHistory.created_at).desc().limit(100).all()


def run_daily_evaluation():

    conversations = get_daily_conversations()

    faithfulness_scores = []

    relevancy_scores = []

    for convo in conversations:

        result = evaluate_response(
            question=convo.message,
            answer=convo.assistant_response,
            context=convo.retrieved_context
        )

        faithfulness_scores.append(
            result["faithfulness"]
        )

        relevancy_scores.append(
            result["answer_relevancy"]
        )

    avg_faithfulness = (
        sum(faithfulness_scores)
        /
        len(faithfulness_scores)
    )

    avg_relevancy = (
        sum(relevancy_scores)
        /
        len(relevancy_scores)
    )

    print(avg_faithfulness)
    print(avg_relevancy)
scheduler.add_job(
    run_daily_evaluation,
    "cron",
    hour=2
)

scheduler.start()