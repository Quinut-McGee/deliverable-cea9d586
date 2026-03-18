from langchain_openai import ChatOpenAI
from langchain.output_parsers import StructuredOutputParser
from langchain.prompts import PromptTemplate
from pydantic import BaseModel
from typing import Optional

from models import JobInput

async def parse_job_request(user_input: str) -> JobInput | None:
    """Parse natural language job request into structured JobInput model."""
    try:
        prompt = PromptTemplate.from_template(
            "Extract job details from: {input}\nOutput JSON with keys: title, description, budget, deadline (ISO format, e.g., 2025-04-05)"
        )
        chain = prompt | ChatOpenAI(model="gpt-4o") | StructuredOutputParser.from_pydantic_model(JobInput)
        result = await chain.ainvoke({"input": user_input})
        return result
    except Exception as e:
        print(f"Failed to parse job: {e}")
        return None