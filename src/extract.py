"""LangChain pipeline that extracts a structured Invoice from raw document text."""
from __future__ import annotations

from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from .config import Settings
from .models import Invoice

_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You extract structured invoice data from raw document text. "
            "Only use information present in the document; do not invent values.",
        ),
        ("human", "Extract the invoice from the following document:\n\n{document}"),
    ]
)


def build_extractor(settings: Settings):
    """Compose the prompt with an LLM configured for structured output."""
    llm = ChatOpenAI(
        model=settings.model_name,
        api_key=settings.openai_api_key,
        temperature=0,
    )
    return _PROMPT | llm.with_structured_output(Invoice)


def extract_invoice(document_text: str, settings: Settings) -> Invoice:
    extractor = build_extractor(settings)
    return extractor.invoke({"document": document_text})
