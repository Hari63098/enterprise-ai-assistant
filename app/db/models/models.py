from sqlalchemy import (
    Column, String, TIMESTAMP, Integer, Numeric, JSON
)
from sqlalchemy import Column, String, Integer, Float, Numeric, TIMESTAMP
# from db.base import Base
import datetime
from sqlalchemy.orm import declarative_base

Base = declarative_base()
# =========================================================
# 1. USERS TABLE
# =========================================================
class User(Base):
    __tablename__ = "users"
    __table_args__ = {"schema": "enterprise_application"}

    user_id = Column(String, primary_key=True)
    first_name = Column(String)
    last_name = Column(String)
    email = Column(String)
    phone_number = Column(String)
    created_on = Column(TIMESTAMP, default=datetime.datetime.utcnow)
    password  = Column(String)


# =========================================================
# 2. ORDER DETAILS TABLE
# =========================================================
class OrderDetails(Base):
    __tablename__ = "order_details"
    __table_args__ = {"schema": "enterprise_application"}

    order_id = Column(String, primary_key=True)
    user_id = Column(String)

    order_status = Column(String)
    payment_status = Column(String)
    shipment_status = Column(String)

    total_payment = Column(String)

    order_date = Column(TIMESTAMP)
    expected_delivery_date = Column(TIMESTAMP)
    delivered_dat = Column(TIMESTAMP)

    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


# =========================================================
# 3. ORDER REFUND DETAILS TABLE
# =========================================================
class OrderRefundDetails(Base):
    __tablename__ = "order_refund_details"
    __table_args__ = {"schema": "enterprise_application"}

    refund_id = Column(String, primary_key=True)
    order_id = Column(String)
    user_id = Column(String)

    refund_reason = Column(String)
    refund_status = Column(String)
    refund_type = Column(String)

    refund_amount = Column(Numeric(10, 2))

    request_date = Column(TIMESTAMP)
    approval_date = Column(TIMESTAMP)
    processed_date = Column(TIMESTAMP)

    refund_method = Column(String)

    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)


# =========================================================
# 4. AI CONVERSATIONS TABLE
# =========================================================
class AIConversation(Base):
    __tablename__ = "ai_conversations"
    __table_args__ = {"schema": "enterprise_application"}

    id = Column(String, primary_key=True)

    user_id = Column(String)
    session_id = Column(String)

    conversation_title = Column(String)
    communication_channel = Column(String)
    conversation_status = Column(String)

    started_at = Column(TIMESTAMP)
    ended_at = Column(TIMESTAMP)

    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)




class AuditLog(Base):
    __tablename__ = "audit_logs"
    __table_args__ = {"schema": "enterprise_application"}
    corelation_id = Column(String, primary_key=True)
    url = Column(String, nullable=True)
    error_message = Column(String, nullable=True)
    request = Column(String, nullable=True)
    response = Column(String, nullable=True)
    log_time = Column(TIMESTAMP, nullable=True)
    status_code = Column(Integer, nullable=True)
    latency_ms = Column(Numeric, nullable=True)
    intent = Column(String, nullable=True)
    risk_score = Column(Float, nullable=True)
    decision = Column(String, nullable=True)
    model_name = Column(String, nullable=True)
    user_id = Column(String, nullable=True)


class ConversationHistory(Base):
    __tablename__ = "chat_conversation"
    __table_args__ = {"schema": "enterprise_application"}
    id = Column(String, primary_key = True)
    user_id = Column(String)
    session_id = Column(String)
    conversation_id = Column(String)
    message = Column(String)
    created_at = Column(TIMESTAMP)
    role = Column(String)




class ModelEvaluation(Base):

    __tablename__ = "model_evaluation"
    __table_args__ = {"schema": "enterprise_application"}
    evaluation_id = Column(
        Integer,
        primary_key=True
    )

    conversation_id = Column(
       String
    )

    faithfulness = Column(
        Float
    )

    answer_relevancy = Column(
        Float
    )

    created_at = Column(
        TIMESTAMP
    )