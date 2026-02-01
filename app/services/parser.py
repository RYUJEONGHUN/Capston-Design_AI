import json
import boto3
from app.core.config import settings

# Bedrock 클라이언트 설정 (settings의 region_name 사용)
client = boto3.client("bedrock-runtime", region_name=settings.AWS_REGION)

# AI가 참고할 가이드라인 (System Prompt)
PARSING_PROMPT = """당신은 사용자의 질문에서 여행 의도를 분석하는 전문가입니다.
사용자의 질문을 분석하여 반드시 아래의 JSON 형식으로만 답변하세요. 다른 설명은 하지 마세요.

필드 설명:
1. location: 인천 내 구체적인 지역명 (없으면 null)
2. category: CAFE, RESTAURANT, SIGHTSEEING, ACTIVITY 중 하나 (없으면 null)
3. vibe: 분위기나 특징 키워드 (예: '조용한', '바다뷰', '가성비' 등, 없으면 null)
4. companion: 동행인 정보 (예: '친구', '연인', '가족', '혼자' 등, 없으면 null)
5. is_itinerary: 하루 일정이나 코스를 짜달라는 요청인지 여부 (boolean)

응답 예시:
{"location": "송도", "category": "CAFE", "vibe": "분위기 있는", "companion": "연인", "is_itinerary": false}
"""

def parse_user_intent(message: str) -> dict:
    """
    사용자의 질문을 해석하여 검색 조건(JSON)으로 변환합니다.
    """
    try:
        response = client.converse(
            modelId=settings.BEDROCK_MODEL_ID,
            system=[{"text": PARSING_PROMPT}],
            messages=[{"role": "user", "content": [{"text": message}]}],
            inferenceConfig={"maxTokens": 500, "temperature": 0.1}  # 일관성을 위해 낮은 온도 설정
        )

        # 결과 텍스트 추출
        raw_text = response["output"]["message"]["content"][0]["text"]
        
        print(f"DEBUG - AI Raw Response: {raw_text}")
        
        # JSON 문자열을 파이썬 딕셔너리로 변환
        parsed_data = json.loads(raw_text)
        return parsed_data

    except Exception as e:
        print(f"Parsing Error: {e}")
        # 에러 발생 시 기본값 반환
        return {
            "location": None, 
            "category": None, 
            "vibe": None, 
            "companion": None, 
            "is_itinerary": False
        }