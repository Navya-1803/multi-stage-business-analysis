
from services.pipeline_service import (
    business_analysis_pipeline
)


def main():

    print("MULTI-STAGE BUSINESS ANALYSIS SYSTEM")

    print("------------------------------------")

    business_request = input(
        "\nEnter the business request:\n"
    )

    if not business_request.strip():

        print("Error: Request cannot be empty.")

        return

    try:

        result = business_analysis_pipeline.invoke({

            "business_request": business_request

        })


        print("\nBUSINESS ANALYSIS REPORT")

        print("========================")

        print(
            result.model_dump_json(indent=4)
        )


    except Exception as error:

        print("\nPipeline execution failed.")

        print("Error:", error)


if __name__ == "__main__":

    main()
