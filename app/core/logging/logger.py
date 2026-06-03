from app.db.session.database_connection import get_db
from app.db.models.models import AuditLog

import time
import uuid
from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request



class LoggingMiddleware(BaseHTTPMiddleware):

    async def dispatch(self, request: Request, call_next):

        start_time = time.perf_counter()

        corelation_id = str(uuid.uuid4())

        request_body = await request.body()

        error_message = None

        try:

            response = await call_next(request)

            status_code = response.status_code

        except Exception as e:

            status_code = 500
            error_message = str(e)

            raise e

        finally:

            latency_ms = (
                time.perf_counter() - start_time
            ) * 1000

            log_data = {
                "corelation_id": corelation_id,
                "url": str(request.url),
                "request": request_body.decode("utf-8"),
                "response": None,
                "error_message": error_message,
                "status_code": status_code,
                "latency_ms": round(latency_ms, 3),
                "intent": None,
                "risk_score": None,
                "decision": None,
                "model_name": "llama-3.3-70b-versatile",
                "user_id": None
            }

            save_audit_log(log_data)

        return response



def save_audit_log(log_data: dict):

    db = next(get_db())

    try:

        audit = AuditLog(
            corelation_id=log_data.get("corelation_id"),
            url=log_data.get("url"),
            request=log_data.get("request"),
            response=log_data.get("response"),
            error_message=log_data.get("error_message"),
            status_code=log_data.get("status_code"),
            latency_ms=log_data.get("latency_ms"),
            intent=log_data.get("intent"),
            risk_score=log_data.get("risk_score"),
            decision=log_data.get("decision"),
            model_name=log_data.get("model_name"),
            user_id=log_data.get("user_id")
        )

        db.add(audit)
        db.commit()

    except Exception as e:
        print("Audit log insert failed:", str(e))

    finally:
        db.close()