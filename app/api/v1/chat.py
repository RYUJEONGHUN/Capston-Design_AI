from fastapi import APIRouter
from app.schemas.chat import ChatReq
from app.services.parser import parse_user_intent # 새로 만든 파서 임포트

router = APIRouter()

@router.post("/chat")
def chat_endpoint(req: ChatReq):
    # 1. 사용자 질문 파싱 수행
    parsed_result = parse_user_intent(req.message)
    
    # 2. 결과 확인을 위해 파싱된 데이터 그대로 반환
    # 나중에는 이 데이터를 Spring Boot로 보내야 해!
    return {
        "user_message": req.message,
        "parsed_intent": parsed_result
    }