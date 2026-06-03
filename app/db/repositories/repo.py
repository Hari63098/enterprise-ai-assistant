from app.db.models.models import *
import uuid
import datetime
from app.db.session.database_connection import get_db

db = next(get_db())


def save_conversation_history(response,message_request,roles):
    chat = ConversationHistory(
        conversation_id = message_request.conversation_id,
        id =  str(uuid.uuid4()),
        user_id = message_request.user_id,
        session_id = message_request.session_id,
        created_at = datetime.datetime.now(),
        message = response,
        role =roles
    )
    db.add(chat)
    db.commit()
    print("conversation saved successfully to data base....")

def get_conversation_history(
    conversation_id: str,
    limit: int = 6
):

    messages = (
        db.query(ConversationHistory)
        .filter(
            ConversationHistory.conversation_id == conversation_id
        )
        .order_by(ConversationHistory.created_at.desc())
        .limit(limit)
        .all()
    )

    return list(reversed(messages))

def build_memory_context(messages):

    if not messages:
        return ""

    context = ""

    for msg in messages:

        context += (
            f"{msg.role}: {msg.message}\n"
        )

    return context