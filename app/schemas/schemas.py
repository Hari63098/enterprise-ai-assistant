from pydantic import BaseModel
from typing import Literal


class ChatRequest(BaseModel):
    user_id : str
    session_id:str
    conversation_id:str
    request_id:str
    message : str


class IntentResponse(BaseModel):
    intent: Literal[
        "ORDER_TRACKING",
        "REFUND_STATUS",
        "RETURN_POLICY",
        "ORDER_CANCEL",
        "GREETING",
        "ESCALATION",
        "GENERAL_QUERY",
        "REFUND_POLICY"
    ]
    confidence:float


class ChatResponse(BaseModel):

    success: bool
    intent: str
    response: str
