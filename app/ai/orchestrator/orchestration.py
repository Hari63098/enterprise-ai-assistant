from app.ai.prompts.system_prompt import INTENT_CLASSIFIER_PROMPT,FINAL_SYSTEM_PROMPT
import os
from dotenv import load_dotenv
import json
from app.schemas.schemas import * 
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from app.ai.gurdrails.hallucination_guard import hallucination_score
from app.ai.gurdrails.output_validator import output_validator

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

main_llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=GROQ_API_KEY
    # SYSTEM_PROMPT = FINAL_SYSTEM_PROMPT
)
llm = main_llm.with_structured_output(ChatResponse)

def orchestrator(
    message: str,
    intent,
    context: str = None,
    memory_context :str = None
):

    prompt = f"""
    {FINAL_SYSTEM_PROMPT}

    Intent:
    {intent}

    User Question:
    {message}
    """
    # -----------------------------
    # ADD RAG CONTEXT IF AVAILABLE
    # -----------------------------
    if context:
        prompt += f"""
        Context:
        {context}
        """
    if memory_context:
        prompt += f"""
        Context:
        {memory_context}
        """

    response = main_llm.invoke(prompt)
    hallucination_result = hallucination_score(response.content)
    validator_result = output_validator(response.content)
    if not validator_result["is_valid"]:

        return ChatResponse(
            success=False,
            intent="BLOCKED",
            response="Response blocked due to enterprise validation policy."
        )


    if hallucination_result["is_risky"]:

        return ChatResponse(
            success=False,
            intent="REVIEW",
            response="The generated response could not be validated confidently."
        )  
    print(response.content)
    return ChatResponse(
        success=True,
        intent=intent,
        response=response.content
    )





def orchestrator_stream(
    message: str,
    intent,
    context: str = None,
    memory_context: str = None
):

    prompt = f"""
    {FINAL_SYSTEM_PROMPT}

    Intent:
    {intent}

    User Question:
    {message}
    """

    if context:
        prompt += f"""

        Context:
        {context}
        """

    if memory_context:
        prompt += f"""

        Conversation History:
        {memory_context}
        """

    full_response = ""

    for chunk in main_llm.stream(prompt):

        if chunk.content:

            full_response += chunk.content

            yield chunk.content

    # Optional: Guardrails AFTER complete response

    hallucination_result = hallucination_score(full_response)

    validator_result = output_validator(full_response)

    if not validator_result["is_valid"]:
        print("Output validation failed")

    if hallucination_result["is_risky"]:
        print("Hallucination detected")

