import os
from dotenv import load_dotenv
from crewai.llms.providers.openai_compatible.completion import OpenAICompletion

# Load variable from .env to environment
load_dotenv()

def get_llm(model: str = "meta/llama-3.1-8b-instruct", temperature: float = 0.7):
    """
    Membuat instance LLM yang terhubung ke NVIDIA NIM (OpenAI-compatible).
    """
    api_key = os.getenv("NVIDIA_API_KEY")

    if not api_key:
        raise ValueError(
            "NVIDIA_API_KEY tidak ditemukan. "
            "Pastikan file .env sudah ada dan berisi API Key yang valid."
        )

    return OpenAICompletion(
        model=model,
        api_key=api_key,
        base_url="https://integrate.api.nvidia.com/v1",
        temperature=temperature,
        top_p=0.7,
        max_tokens=1024,
        stream=True,
    )