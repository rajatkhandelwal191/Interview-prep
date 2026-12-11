from pydantic import BaseModel, Field
from langchain_openai import ChatOpenAI


# 1. Define the exact JSON schema you want the LLM to return using Pydantic.
class CandidateProfile(BaseModel):
    name: str = Field(description="Candidate's full name")
    years_experience: int = Field(description="Total years of experience")
    skills: list[str] = Field(description="List of technical skills")


# 2. Bind the schema to the LLM with `with_structured_output`.
# Why? Guarantees the LLM returns a validated `CandidateProfile` object (no broken JSON parsing).
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
structured_llm = llm.with_structured_output(CandidateProfile)

# Example usage (requires OPENAI_API_KEY):
# result = structured_llm.invoke("Rajat has 4 years of experience in Python, FastAPI, and LangGraph.")
# print(result.name, result.years_experience, result.skills)
