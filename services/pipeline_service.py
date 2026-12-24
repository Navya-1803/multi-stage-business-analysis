
"""
Multi-Stage Business Analysis Pipeline.

Stages:
1. Requirement Extraction
2. Requirement Classification
3. Relevant Information Identification
4. Business Analysis Generation
5. Final Output Validation

Technology:
- LangChain
- LCEL
- Gemini
- Pydantic
"""

from langchain_core.runnables import (
    RunnableLambda,
    RunnablePassthrough
)

from models.schemas import (
    RequirementExtraction,
    RequirementClassification,
    RelevantInformation,
    BusinessAnalysis,
    FinalBusinessReport
)

from services.llm_service import model

from prompts.analysis_prompts import (
    extraction_prompt,
    classification_prompt,
    information_prompt,
    analysis_prompt
)


#Stage 1 - Requirement Extraction 


extraction_chain = (

    extraction_prompt

    | model.with_structured_output(
        RequirementExtraction
    )

)


# Stage 2 - Requirement Classification 


classification_chain = (

    classification_prompt

    | model.with_structured_output(
        RequirementClassification
    )

)


# Stage 3 - Relevent Information Identification


information_chain = (

    information_prompt

    | model.with_structured_output(
        RelevantInformation
    )

)


# Stage 4 - Business Analysis Generation 


analysis_chain = (

    analysis_prompt

    | model.with_structured_output(
        BusinessAnalysis
    )

)


# Helper Function - Prepare Input for each stage


def prepare_extraction_input(data: dict) -> dict:
    """
    Prepare input for requirement extraction.
    """

    return {
        "business_request": data["business_request"]
    }


def prepare_classification_input(data: dict) -> dict:
    """
    Prepare extracted requirements for classification.
    """

    return {
        "requirements": data["requirements"].model_dump()
    }


def prepare_information_input(data: dict) -> dict:
    """
    Prepare information for relevant information
    identification.
    """

    return {
        "business_request": data["business_request"],

        "requirements": data["requirements"].model_dump(),

        "classifications": (
            data["classification"].model_dump()
        )
    }


def prepare_analysis_input(data: dict) -> dict:
    """
    Prepare all previous stage outputs
    for business analysis generation.
    """

    return {
        "business_request": data["business_request"],

        "requirements": data["requirements"].model_dump(),

        "classifications": (
            data["classification"].model_dump()
        ),

        "relevant_information": (
            data["relevant_information"].model_dump()
        )
    }


def prepare_final_report(data: dict) -> dict:
    """
    Combine outputs from all four processing stages
    into the final report structure.
    """

    return {
        "requirements": data["requirements"],

        "classification": data["classification"],

        "relevant_information": (
            data["relevant_information"]
        ),

        "analysis": data["analysis"],

        "validation_status": "Validated"
    }


# Final output validation


def validate_report(data: dict) -> FinalBusinessReport:
    """
    Validate the complete business analysis report.

    Pydantic validates the data types and schema.
    Additional Python conditions validate business rules.
    """

    # Validate the complete report using Pydantic.

    report = FinalBusinessReport.model_validate(data)

    # Validate extracted requirements.

    if not report.requirements.requirements:

        raise ValueError(
            "No business requirements were extracted."
        )

    if report.requirements.employee_count is not None:

        if report.requirements.employee_count <= 0:

            raise ValueError(
                "Employee count must be greater than zero."
            )

    if report.requirements.budget_inr is not None:

        if report.requirements.budget_inr < 0:

            raise ValueError(
                "Budget cannot be negative."
            )

    # Validate requirement classification.

    if not report.classification.classifications:

        raise ValueError(
            "Requirement classification is missing."
        )

    # Validate relevant information.

    if not report.relevant_information.identified_information:

        raise ValueError(
            "Relevant information is missing."
        )

    # Validate generated analysis.

    if not report.analysis.financial_analysis.strip():

        raise ValueError(
            "Financial analysis cannot be empty."
        )

    if not report.analysis.operational_analysis.strip():

        raise ValueError(
            "Operational analysis cannot be empty."
        )

    if not report.analysis.technical_analysis.strip():

        raise ValueError(
            "Technical analysis cannot be empty."
        )

    if not report.analysis.recommendations:

        raise ValueError(
            "At least one recommendation is required."
        )

    if not report.analysis.conclusion.strip():

        raise ValueError(
            "Business analysis conclusion cannot be empty."
        )

    return report


# Build the five stage LCEL pipeline

# Stage 1:
# Preserve original input and add extracted requirements.

stage_1 = RunnablePassthrough.assign(

    requirements=(

        RunnableLambda(prepare_extraction_input)

        | extraction_chain

    )

)


# Stage 2:
# Preserve existing information and add classification.

stage_2 = RunnablePassthrough.assign(

    classification=(

        RunnableLambda(prepare_classification_input)

        | classification_chain

    )

)


# Stage 3:
# Identify relevant and missing information.

stage_3 = RunnablePassthrough.assign(

    relevant_information=(

        RunnableLambda(prepare_information_input)

        | information_chain

    )

)


# Stage 4:
# Generate the complete business analysis.

stage_4 = RunnablePassthrough.assign(

    analysis=(

        RunnableLambda(prepare_analysis_input)

        | analysis_chain

    )

)


# Stage 5:
# Combine all stage outputs and validate the final report.

stage_5 = (

    RunnableLambda(prepare_final_report)

    | RunnableLambda(validate_report)

)


# Complete Business Analysis Pipeline

business_analysis_pipeline = (

    stage_1

    | stage_2

    | stage_3

    | stage_4

    | stage_5

)
