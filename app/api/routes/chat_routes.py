import os
# from dotenv import getenv
from fastapi import FastAPI
from app.schemas.schemas import ChatRequest,ChatResponse, IntentResponse
from app.ai.classifier.query_classifier import query_classifier
from app.db.session.database_connection import get_db
from app.db.models.models import *
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends
from app.ai.agents.sql_agents import sql_tool
from app.rag.vectorstore.vector_index_manager import vector_store_manager
from app.rag.retrival.retriever import doc_retriever
from app.utils.helper import get_filter_type
from app.ai.orchestrator.orchestration import orchestrator,orchestrator_stream
from app.ai.gurdrails.final_guardrail_orchestration import run_guardrails
from app.db.repositories.repo import save_conversation_history,get_conversation_history,build_memory_context
from fastapi.responses import StreamingResponse
from app.ai.memory.redis_memory import *
router = APIRouter()
# app = FastAPI()

@router.post("/chat",response_model = ChatResponse)
async def chat_response(message_request:ChatRequest,db:Session = Depends(get_db)):
    # vector_store_manager()
    # cached_response = get_cached_response(
    # message_request.message
    # )

    # if cached_response:
    #     print("cached response",cached_response)
    #     return ChatResponse(
    #         success=True,
    #         intent="Cached response",
    #         response=cached_response
    #     )
    save_conversation_history(message_request.message ,message_request,"User")
    guardrails_decision = run_guardrails(message_request.message)
    if guardrails_decision["decision"] == "BLOCK":
        print(guardrails_decision["decision"])
        return ChatResponse(
                success=False,
                intent="BLOCKED",
                response="Request blocked due to security policy validation."
            )
    intent = query_classifier(message_request.message)

    doc_type = get_filter_type(intent.intent)
    user_question = message_request.message
    retriever = doc_retriever()

    retriever_response = retriever.invoke(user_question)
    filtered_docs = [
        doc for doc in retriever_response
        if doc.metadata.get("document_type") == doc_type
    ]
    if  filtered_docs:
        context_docs = "\n\n".join(
            [doc.page_content for doc in filtered_docs]
        )
        context = context_docs
    # print(context)
    if intent.intent in ('ORDER_TRACKING','REFUND_STATUS','GREETING','ESCALATION'):
        resp = sql_tool.invoke({
        "user_message": message_request.message,
        "intent_name": intent.intent
        })
        context = resp.get('output')
    
    # print("context of the message:  ",context,intent.intent)
    messages = get_conversation_history(message_request.conversation_id)
    memory_context = build_memory_context(messages)
    final_response = orchestrator(message_request.message,intent.intent,context,memory_context)
    # if intent:
    #     # resp = sql_tool.invoke(message_request.message,intent.intent)
    #     resp = sql_tool.invoke({
    #     "user_message": message_request.message,
    #     "intent_name": intent.intent
    #     })
    save_conversation_history(str(final_response.response),message_request,"Assistant")
    # save_cached_response(message_request.message,final_response.response)
    print("final response",final_response)
    # return StreamingResponse(
    #     orchestrator_stream(
    #         message=message_request.message,
    #         context=context,
    #         intent=intent.intent,
    #         memory_context=memory_context
    #     ),
    #     media_type="text/plain"
    # )
    return final_response



 