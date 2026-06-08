from datasets import Dataset
from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy
)

def evaluate_response(
    question,
    answer,
    context
):

    dataset = Dataset.from_dict(
        {
            "question": [question],
            "answer": [answer],
            "contexts": [[context]]
        }
    )

    result = evaluate(
        dataset,
        metrics=[
            faithfulness,
            answer_relevancy
        ]
    )

    return {
        "faithfulness":
        result["faithfulness"],

        "answer_relevancy":
        result["answer_relevancy"]
    }