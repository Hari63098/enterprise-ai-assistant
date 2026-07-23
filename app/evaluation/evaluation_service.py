
from app.evaluation.ragas_evaluator import evaluate_response


def run_daily_evaluation():

    conversations = get_conversations()

    for convo in conversations:

        score = evaluate_response(
            question=convo.question,
            answer=convo.answer,
            context=convo.context
        )

        print(score)