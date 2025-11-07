from fastapi import APIRouter, Depends
from typing import List
from datetime import datetime, timezone, time, timedelta

from database import (
    get_owned_collection,
    get_wanted_collection,
)
from model.common import MessageResponse
from model.courts import (
    PostOwnedRequest,
    SearchOwnedRequest,
    SearchOwnedResponse,
    PostWantedRequest,
    SearchWantedRequest,
    SearchWantedResponse
)
from utils.security import get_current_user

router = APIRouter(prefix="/courts", tags=["courts"])

# 暂不清楚存在意义
async def _require_user(current_user: str) -> str:
    return current_user

# 发布已有场地信息
@router.post("/owned/post", response_model=MessageResponse)
async def post_owned(payload: PostOwnedRequest, current_user: str = Depends(get_current_user)):
    username = await _require_user(current_user)
    owned = get_owned_collection()
    start_at = datetime.combine(payload.start_date, payload.start_time, tzinfo=timezone.utc)
    end_at = datetime.combine(payload.start_date, payload.end_time, tzinfo=timezone.utc)
    doc = {
        "username": username,
        "court_id": payload.court_id,
        "start_at": start_at,
        "end_at": end_at,
        "created_at": datetime.now(timezone.utc),
    }
    await owned.insert_one(doc)
    return MessageResponse(message="发布已有场地成功")

# 搜索已有场地信息
@router.post("/owned/search", response_model=List[SearchOwnedResponse])
async def search_owned(payload: SearchOwnedRequest):
    owned = get_owned_collection()
    q = {}
    if payload.court_id is not None:
        q["court_id"] = payload.court_id
    # 构造基于 start_at 的筛选
    if payload.start_date is not None and payload.start_time is not None:
        q["start_at"] = datetime.combine(payload.start_date, payload.start_time, tzinfo=timezone.utc)
    elif payload.start_date is not None:
        start_day = datetime.combine(payload.start_date, time.min, tzinfo=timezone.utc)
        next_day = start_day + timedelta(days=1)
        q["start_at"] = {"$gte": start_day, "$lt": next_day}
    # 可选按 end_time 精确匹配
    if payload.end_time is not None and payload.start_date is not None:
        q["end_at"] = datetime.combine(payload.start_date, payload.end_time, tzinfo=timezone.utc)

    cursor = owned.find(q).sort([("start_at", 1)])
    results = []
    async for d in cursor:
        start_at_val = d.get("start_at")
        end_at_val = d.get("end_at")
        results.append(
            SearchOwnedResponse(
                owned_user_name=d["username"],
                court_id=d["court_id"],
                start_date=start_at_val.date() if start_at_val else None,
                start_time=start_at_val.time() if start_at_val else None,
                end_time=end_at_val.time() if end_at_val else None,
            )
        )
    return results

# 发布需求场地信息
@router.post("/wanted/post", response_model=MessageResponse)
async def post_wanted(payload: PostWantedRequest, current_user: str = Depends(get_current_user)):
    username = await _require_user(current_user)
    wanted = get_wanted_collection()
    start_at = datetime.combine(payload.start_date, payload.start_time, tzinfo=timezone.utc)
    end_at = datetime.combine(payload.start_date, payload.end_time, tzinfo=timezone.utc)
    doc = {
        "username": username,
        "court_id": payload.court_id,
        "start_at": start_at,
        "end_at": end_at,
        "created_at": datetime.now(timezone.utc),
    }
    await wanted.insert_one(doc)
    return MessageResponse(message="发布需求场地成功")

# 搜索需求场地信息
@router.post("/wanted/search", response_model=List[SearchWantedResponse])
async def search_wanted(payload: SearchWantedRequest):
    wanted = get_wanted_collection()
    q = {}
    if payload.court_id is not None:
        q["court_id"] = payload.court_id
    if payload.start_date is not None and payload.start_time is not None:
        q["start_at"] = datetime.combine(payload.start_date, payload.start_time, tzinfo=timezone.utc)
    elif payload.start_date is not None:
        start_day = datetime.combine(payload.start_date, time.min, tzinfo=timezone.utc)
        next_day = start_day + timedelta(days=1)
        q["start_at"] = {"$gte": start_day, "$lt": next_day}
    if payload.end_time is not None and payload.start_date is not None:
        q["end_at"] = datetime.combine(payload.start_date, payload.end_time, tzinfo=timezone.utc)

    cursor = wanted.find(q).sort([("start_at", 1)])
    results = []
    async for d in cursor:
        start_at_val = d.get("start_at")
        end_at_val = d.get("end_at")
        results.append(
            SearchWantedResponse(
                wanted_user_name=d["username"],
                court_id=d["court_id"],
                start_date=start_at_val.date() if start_at_val else None,
                start_time=start_at_val.time() if start_at_val else None,
                end_time=end_at_val.time() if end_at_val else None,
            )
        )
    return results


