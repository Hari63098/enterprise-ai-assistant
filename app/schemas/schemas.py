from pydantic import BaseModel
from typing import Literal


class ChatRequest(BaseModel):
    user_id : str
    session_id:str
    conversation_id:str
    request_id:str
    message : str

class LoginRequest(BaseModel):
    email:str
    password:str

class Token(BaseModel):
    access_token:str
    token_type:str

class LoginResponse(BaseModel):
    token:str
    token_type:str

class RegisterRequest(BaseModel):
    email:str
    first_name:str
    last_name:str
    number:str
    username:str
    password:str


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
