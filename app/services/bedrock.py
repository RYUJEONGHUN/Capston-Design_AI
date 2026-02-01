# app/services/bedrock.py
import boto3
from core.config import settings  # 아까 만든 설정을 가져옴

# settings 객체에서 값을 꺼내서 클라이언트 생성
client = boto3.client(
    "bedrock-runtime", 
    region_name=settings.AWS_REGION
)

SYSTEM_PROMPT = """You are "IncheonMate", a travel companion chatbot... (기존 프롬프트)"""

def ask_bedrock(message: str) -> str:
    """
    사용자의 메시지를 받아 Bedrock 모델의 응답을 반환하는 핵심 함수
    """
    # 하드코딩 대신 settings.BEDROCK_MODEL_ID 사용!
    resp = client.converse(
        modelId=settings.BEDROCK_MODEL_ID,
        system=[{"text": SYSTEM_PROMPT}],
        messages=[{"role": "user", "content": [{"text": message}]}],
        inferenceConfig={"maxTokens": 800, "temperature": 0.4},
    )
    
    blocks = resp["output"]["message"]["content"]
    return "".join(b.get("text", "") for b in blocks)