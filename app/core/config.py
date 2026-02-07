# app/core/config.py
import os
from pydantic_settings import BaseSettings
import boto3


class Settings(BaseSettings):
    # 기본값 설정 및 환경 변수(.env)에서 읽어오기
    AWS_REGION: str = os.getenv("AWS_REGION", "us-east-1")
    BEDROCK_MODEL_ID: str = os.getenv("BEDROCK_MODEL_ID", "anthropic.claude-3-5-haiku-20241022-v1:0")
    
    class Config:
        env_file = ".env"

settings = Settings()


bedrock_client = boto3.client(
    "bedrock-runtime",
    region_name=settings.AWS_REGION
)