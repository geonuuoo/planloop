import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
MODEL = os.getenv("OPENAI_MODEL", "openrouter/auto")

if not API_KEY:
    raise ValueError("OPENAI_API_KEY가 .env에 설정되지 않았습니다.")

client = OpenAI(
    api_key=API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return text

    # 깨진 유니코드 surrogate 문자 제거
    return text.encode("utf-8", "ignore").decode("utf-8", "ignore")


def ask_llm(system_prompt: str, user_prompt: str) -> str:
    system_prompt = clean_text(system_prompt)
    user_prompt = clean_text(user_prompt)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.7,
    )

    content = response.choices[0].message.content

    if content is None:
        return ""

    return clean_text(content).strip()