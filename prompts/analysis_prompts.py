
from langchain_core.prompts import ChatPromptTemplate


# STAGE 1: REQUIREMENT EXTRACTION

extraction_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are a business requirements analyst.

        Extract all explicit business requirements
        from the supplied request.

        Identify:
        - Requirements
        - Location
        - Employee count
        - Budget in INR
        - Timeline

        Do not invent missing information.
        Use null for unavailable optional values.
        """
    ),

    (
        "human",
        """
        Business Request:

        {business_request}
        """
    )

])


# STAGE 2: REQUIREMENT CLASSIFICATION

classification_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are a business requirement classifier.

        Classify the extracted requirements into:

        - Financial
        - Operational
        - Technical
        - Infrastructure

        Identify all relevant categories.
        Explain the classification briefly.
        """
    ),

    (
        "human",
        """
        Extracted Requirements:

        {requirements}
        """
    )

])


# STAGE 3: RELEVANT INFORMATION IDENTIFICATION

information_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are a business information analyst.

        Identify:

        1. Available information.
        2. Missing information.
        3. Important constraints.

        Do not invent values.
        Clearly distinguish known facts
        from missing information.
        """
    ),

    (
        "human",
        """
        Business Request:
        {business_request}

        Extracted Requirements:
        {requirements}

        Classifications:
        {classifications}
        """
    )

])


# STAGE 4: BUSINESS ANALYSIS GENERATION

analysis_prompt = ChatPromptTemplate.from_messages([

    (
        "system",
        """
        You are an experienced business analyst.

        Generate a structured business assessment.

        Include:

        - Financial analysis
        - Operational analysis
        - Technical analysis
        - Risk analysis
        - Recommendations
        - Conclusion

        Use only the supplied information.

        Do not invent financial figures,
        vendor details or operational facts.

        Highlight uncertainties.
        """
    ),

    (
        "human",
        """
        Original Business Request:
        {business_request}

        Requirements:
        {requirements}

        Classification:
        {classifications}

        Relevant Information:
        {relevant_information}
        """
    )

])
