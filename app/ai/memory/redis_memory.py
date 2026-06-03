
import json
import os
import redis
from dotenv import load_dotenv

load_dotenv()


redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=int(os.getenv("REDIS_PORT", 6379)),
    db=int(os.getenv("REDIS_DB", 0)),
    decode_responses=True
)
print("redis configuration....",redis_client)


def save_session_context(
    session_id: str,
    context: dict,
    expiry_seconds: int = 3600
):
    redis_client.setex(
        f"session:{session_id}",
        expiry_seconds,
        json.dumps(context)
    )


def get_session_context(
    session_id: str
) -> dict:

    data = redis_client.get(
        f"session:{session_id}"
    )

    return json.loads(data) if data else {}


def delete_session_context(
    session_id: str
):

    redis_client.delete(
        f"session:{session_id}"
    )


def save_conversation_context(
    conversation_id: str,
    context: str,
    expiry_seconds: int = 1800
):
    redis_client.setex(
        f"conversation:{conversation_id}",
        expiry_seconds,
        context
    )


def get_conversation_context(
    conversation_id: str
):

    return redis_client.get(
        f"conversation:{conversation_id}"
    )


def delete_conversation_context(
    conversation_id: str
):

    redis_client.delete(
        f"conversation:{conversation_id}"
    )


def save_cached_response(
    query: str,
    response: str,
    expiry_seconds: int = 3600
):

    redis_client.setex(
        f"response:{query.lower()}",
        expiry_seconds,
        response
    )


def get_cached_response(
    query: str
):

    return redis_client.get(
        f"response:{query.lower()}"
    )


def delete_cached_response(
    query: str
):

    redis_client.delete(
        f"response:{query.lower()}"
    )

# ==========================================
# CURRENT ORDER CONTEXT
# ==========================================

def save_current_order(
    session_id: str,
    order_id: str,
    expiry_seconds: int = 3600
):

    redis_client.setex(
        f"current_order:{session_id}",
        expiry_seconds,
        order_id
    )


def get_current_order(
    session_id: str
):

    return redis_client.get(
        f"current_order:{session_id}"
    )

# ==========================================
# CURRENT REFUND CONTEXT
# ==========================================

def save_current_refund(
    session_id: str,
    refund_id: str,
    expiry_seconds: int = 3600
):

    redis_client.setex(
        f"current_refund:{session_id}",
        expiry_seconds,
        refund_id
    )


def get_current_refund(
    session_id: str
):

    return redis_client.get(
        f"current_refund:{session_id}"
    )

# ==========================================
# GENERIC METHODS
# ==========================================

def set_value(
    key: str,
    value: str,
    expiry_seconds: int = 3600
):

    redis_client.setex(
        key,
        expiry_seconds,
        value
    )


def get_value(
    key: str
):

    return redis_client.get(key)


def delete_key(
    key: str
):

    redis_client.delete(key)


def key_exists(
    key: str
) -> bool:

    return bool(
        redis_client.exists(key)
    )


def clear_all_cache():

    redis_client.flushdb()