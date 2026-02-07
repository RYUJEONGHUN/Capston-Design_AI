# app/schemas/chat.py
from pydantic import BaseModel, ConfigDict, AliasGenerator
from pydantic.alias_generators import to_camel
from typing import List, Optional

# 공통 설정을 가진 베이스 모델
class CamelModel(BaseModel):
    model_config = ConfigDict(
        alias_generator=AliasGenerator(
            validation_alias=to_camel,  # 들어올 때 (Java -> Python) CamelCase 허용
            serialization_alias=to_camel, # 나갈 때 (Python -> JSON) CamelCase로 변환
        ),
        populate_by_name=True # snake_case로도 접근 가능하게 설정
    )

# 장소 상세 정보 모델 (Spring Boot의 Place와 필드명 일치)
class PlaceResponse(CamelModel):
    id: Optional[str] = None
    kakao_id: str
    name: str
    address: str
    category_group: str
    x: float
    y: float
    expert_comment: Optional[str] = None
    our_rating: float
    thumbnail_url: Optional[str] = None
    tags: List[str]

# 최종 채팅 응답 모델
class ChatResponse(BaseModel):
    user_message: str
    parsed_intent: dict
    recommendations: List[PlaceResponse]

class ChatReq(BaseModel):
    message: str

class ChatRes(BaseModel):
    reply: str