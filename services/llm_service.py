from langchain.chat_models import init_chat_model

from app.config import (
    GOOGLE_API_KEY,
    GEMINI_MODEL
)


model = init_chat_model(

    GEMINI_MODEL,

    model_provider="google-genai",

    api_key=GOOGLE_API_KEY,

    temperature=0.1,

    max_retries=2

)