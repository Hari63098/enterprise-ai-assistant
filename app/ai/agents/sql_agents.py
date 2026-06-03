from langchain_community.utilities import SQLDatabase
import os, urllib.parse
from langchain.tools import tool
from dotenv import load_dotenv
from langchain_community.agent_toolkits.sql.base import create_sql_agent
from app.ai.classifier.query_classifier import base_llm
from app.db.session.database_connection import get_db
from app.ai.prompts.system_prompt import SQL_PROMPT,INTENT_EXECUTION_CONFIG
# db = next(get_db())
load_dotenv()

DB_USER = os.getenv("DATA_BASE_USER")
DB_PASSWORD = urllib.parse.quote_plus(os.getenv("DATA_BASE_PASSWORD"))  # encodes special chars
DB_HOST = os.getenv("DATA_BASE_HOST")
DB_PORT = os.getenv("DATA_BASE_PORT")
DB_NAME = os.getenv("DATA_BASE_NAME")

SQLALCHEMY_DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
def format_user_query(user_input: str) -> str:
    # user_input = "track the status of order ORD2162516"
    return f"User request: {user_input}. Generate a safe SQL SELECT query."
@tool
def sql_tool(user_message: str, intent_name: str):
    """
    Generate and execute safe SQL queries for enterprise_application.

    This tool translates a natural language request into a SQL SELECT query
    based on the provided intent (e.g., ORDER_TRACKING, REFUND_STATUS).
    It uses LangChain's SQL agent to query the enterprise_application schema
    and return results.

    Parameters
    ----------
    user_message : str
        The user's natural language request (e.g., "track the status of order ORD2162516").
    intent_name : str
        The classified intent guiding query strategy (e.g., "ORDER_TRACKING").

    Returns
    -------
    str
        Query results or agent response as a string.

    Safety
    ------
    - Only SELECT queries are allowed.
    - Restricted to the 'enterprise_application' schema.
    - Use with a read-only database user to prevent destructive operations.
    """

    config = INTENT_EXECUTION_CONFIG.get(intent_name)

    if not config or config["execution_type"] != "SQL_AGENT":
        return {"error": "Intent not configured for SQL agent"}

    tables = config.get("tables", [])
    strategy = config.get("query_strategy")

    query_prompt = f"""
    Strategy: {strategy}
    User request: {user_message}

    Generate a safe SQL SELECT query using schema 'enterprise_application'.
    You may query  tables in the schema.
    Never generate INSERT, UPDATE, DELETE, DROP, or ALTER.
    """

    print(query_prompt)

    db = SQLDatabase.from_uri(SQLALCHEMY_DATABASE_URL, schema="enterprise_application")
    sql_agent = create_sql_agent(
        llm=base_llm,
        db=db,
        agent_type="zero-shot-react-description",
        verbose=False
    )

    response = sql_agent.invoke(query_prompt)

    print("Agent response:", response)
    return response