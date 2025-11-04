from fastapi import APIRouter, HTTPException, Header
from typing import List, Optional
from datetime import datetime, timezone, time, timedelta

from database import (
    get_users_collection,
    get_owned_collection,
    get_wanted_collection,
)
from model.model import (
    PostOwnedRequest,
    SearchOwnedRequest,
    SearchOwnedResponse,
    PostWantedRequest,
    SearchWantedRequest,
    SearchWantedResponse,
    MessageResponse,
)
from config import settings
from utils.jwt import verify_jwt

router = APIRouter(prefix="/courts", tags=["courts"])


async def _require_user(authorization: Optional[str]) -> str:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=401, detail="未登录：缺少 Bearer Token")
    token = authorization.split(" ", 1)[1]
    try:
        payload = verify_jwt(token, secret=settings.JWT_SECRET, algorithms=[settings.JWT_ALGORITHM])
    except Exception as e:
        raise HTTPException(status_code=401, detail="无效或过期的 Token")
    username = payload.get("sub")
    if not username:
        raise HTTPException(status_code=401, detail="Token 缺少主体信息")
    users = get_users_collection()
    user = await users.find_one({"username": username})
    if not user:
        raise HTTPException(status_code=401, detail="未登录：用户不存在")
    return username


@router.post("/owned/post", response_model=MessageResponse)
async def post_owned(payload: PostOwnedRequest, authorization: Optional[str] = Header(default=None, alias="Authorization")):
    username = await _require_user(authorization)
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
                court_id=d["court_id"],
                start_date=start_at_val.date() if start_at_val else None,
                start_time=start_at_val.time() if start_at_val else None,
                end_time=end_at_val.time() if end_at_val else None,
            )
        )
    return results


@router.post("/wanted/post", response_model=MessageResponse)
async def post_wanted(payload: PostWantedRequest, authorization: Optional[str] = Header(default=None, alias="Authorization")):
    username = await _require_user(authorization)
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
                court_id=d["court_id"],
                start_date=start_at_val.date() if start_at_val else None,
                start_time=start_at_val.time() if start_at_val else None,
                end_time=end_at_val.time() if end_at_val else None,
            )
        )
    return results


