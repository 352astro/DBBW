from fastapi import APIRouter, Depends
from datetime import datetime, timezone

from model.common import MessageResponse
from model.exchange import ExchangeRequest, ExchangeResponse
from utils.security import get_current_user
from database import get_exchange_collection


router = APIRouter(prefix="/exchange", tags=["exchange"])

# 暂不清楚存在意义
async def _require_user(current_user: str) -> str:
    return current_user

@router.post("/request", response_model=MessageResponse)
async def ExchangeReq(payload: ExchangeRequest,current_user: str = Depends(get_current_user)):
    username = await _require_user(current_user)
    exchange = get_exchange_collection()
    doc = {
        "post_user_name" : payload.post_user_name,
        "request_user_name" : username,
        "court_id" : payload.court_id,
        "status": "pending",
        "created_at": datetime.now(timezone.utc),
    }
    await exchange.insert_one(doc)
    return MessageResponse(message="发起交换请求成功")

@router.get("/upload", response_model=ExchangeResponse)
async def UploadRed(current_user: str = Depends(get_current_user)):
    username = await _require_user(current_user)
    exchange = get_exchange_collection()
    # 查询并返回
    ...

@router.post("/complete", response_model=MessageResponse)
async def CompleteRed(payload: ExchangeRequest,current_user: str = Depends(get_current_user)):
    username = await _require_user(current_user)
    exchange = get_exchange_collection()
    # 查询自己作为post的记录，并修改为complete
    ...

@router.post("/refuse", response_model=MessageResponse)
async def CompleteRed(payload: ExchangeRequest,current_user: str = Depends(get_current_user)):
    username = await _require_user(current_user)
    exchange = get_exchange_collection()
    # 查询自己作为post的记录，并修改为refuse
    ...