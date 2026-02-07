import httpx
from fastapi import APIRouter, HTTPException
from app.schemas.chat import ChatReq
from app.services.parser import parse_user_intent # 새로 만든 파서 임포트
from app.core.config import settings
import traceback


router = APIRouter()


# Spring Boot 서버 주소 (도커 환경이라면 서비스 이름인 'springboot-container' 등을 사용)
SPRING_BOOT_URL = "http://backend:8080/api/places/search"

@router.post("/chat")
async def chat_endpoint(request: ChatReq):
    # 1. AI를 통해 질문 분석 (이미 만든 parser.py 활용)
    parsed_intent = parse_user_intent(request.message)
    
    # 2. 분석된 JSON을 들고 Spring Boot에게 데이터 요청 (이게 바로 배달원 코드!)
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(
                SPRING_BOOT_URL, 
                json=parsed_intent,
                timeout=5.0
            )
            response.raise_for_status() # 에러 발생 시 예외 발생
            db_results = response.json() # DB에서 찾은 장소 리스트
        except Exception as e:
            print(f"Spring Boot 통신 에러 상세: {type(e).__name__} - {e}")
            traceback.print_exc() # 💡 에러 스택트레이스를 통째로 찍어봐!
            db_results = []

    # 3. 최종 응답 (나중에는 여기서 AI가 말투를 입혀야 함)
    return {
        "user_message": request.message,
        "parsed_intent": parsed_intent,
        "recommendations": db_results
    }