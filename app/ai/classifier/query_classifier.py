from app.ai.prompts.system_prompt import INTENT_CLASSIFIER_PROMPT
import os
from dotenv import load_dotenv
import json
from app.schemas.schemas import * 
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

base_llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=GROQ_API_KEY
)
llm = base_llm.with_structured_output(IntentResponse)
# print(llm)


# print(prompt_template)
def query_classifier(user_message: str):
    prompt_template = PromptTemplate(
        input_variables=["user_message"],
        template=INTENT_CLASSIFIER_PROMPT
    )
    # print('prompt_template::',prompt_template)
    # Format into a string
    final_prompt = prompt_template.format(user_message=user_message)
    print("final_prompt::", final_prompt)

    # Pass the string to the LLM
    response = llm.invoke(final_prompt)

    # response_content = response.content.strip()
    print("response:",response)
    # formatted_response = IntentResponse(
    #     intent = response_content['intent'],
    #     confidence = response_content['confifence']
    # )
    print(type(response))
    return response