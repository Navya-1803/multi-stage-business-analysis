
from pydantic import BaseModel, Field
from enum import Enum


class RequirementCategory(str, Enum):

    FINANCIAL = "Financial"

    OPERATIONAL = "Operational"

    TECHNICAL = "Technical"

    INFRASTRUCTURE = "Infrastructure"


class RequirementExtraction(BaseModel):

    requirements: list[str]

    location: str | None = None

    employee_count: int | None = Field(
        default=None,
        ge=0
    )

    budget_inr: float | None = Field(
        default=None,
        ge=0
    )

    timeline: str | None = None


class RequirementClassification(BaseModel):

    classifications: list[RequirementCategory]

    explanation: str


class RelevantInformation(BaseModel):

    identified_information: list[str]

    missing_information: list[str]

    important_constraints: list[str]


class BusinessAnalysis(BaseModel):

    financial_analysis: str

    operational_analysis: str

    technical_analysis: str

    risk_analysis: list[str]

    recommendations: list[str]

    conclusion: str


class FinalBusinessReport(BaseModel):

    requirements: RequirementExtraction

    classification: RequirementClassification

    relevant_information: RelevantInformation

    analysis: BusinessAnalysis

    validation_status: str
