from pydantic import BaseModel,Field,validator
from typing import Optional
from datetime import date,time


# ========== 通用响应 ==========
class MessageResponse(BaseModel):
    """通用消息响应"""
    message: str
    data: Optional[dict] = None

class UserRegisterRequest(BaseModel):
    """用户注册请求"""
    username: str = Field(..., min_length=2, max_length=50)
    password: str = Field(..., min_length=6, max_length=100)

class UserLoginRequest(BaseModel):
    """用户登录请求"""
    username: str
    password: str

class CreateCourtRequest(BaseModel):
    """创建场地请求"""
    court_name: str = Field(..., min_length=2, max_length=100)
    court_info: str = Field(..., min_length=2, max_length=200)

class UpdateCourtRequest(BaseModel):
    """更新场地信息请求"""
    court_id: int = Field(..., ge=0, le=1000)
    court_name: str = Field(..., min_length=2, max_length=50)
    court_info: str = Field(..., min_length=0, max_length=200)
    open_time: time
    close_time: time

class SearchCourtRequest(BaseModel):
    """搜索场地请求"""
    court_id: int = Field(..., ge=0, le=1000)

class SearchCourtSingleResponse(BaseModel):
    """搜索场地响应"""
    court_id: int = Field(..., ge=0, le=1000)
    court_name: str = Field(..., min_length=2, max_length=50)
    court_info: str = Field(..., min_length=0, max_length=200)
    open_time: time
    close_time: time


class PostOwnedRequest(BaseModel):
    """发布已有场地请求"""
    court_id: int = Field(..., ge=0, le=1000)
    start_date: date
    start_time: time
    end_time: time

    @validator("end_time")
    def validate_end_time(cls, v, values):
        start_time_value = values.get("start_time")
        if start_time_value is not None and v <= start_time_value:
            raise ValueError("end_time要在start_time之后")
        return v

class UpdateOwnedRequest(BaseModel):
    """更新已有场地请求"""
    court_id: int = Field(..., ge=0, le=1000)
    start_date: date
    start_time: time
    end_time: time

    @validator("end_time")
    def validate_end_time(cls, v, values):
        start_time_value = values.get("start_time")
        if start_time_value is not None and v <= start_time_value:
            raise ValueError("end_time要在start_time之后")
        return v

class SearchOwnedRequest(BaseModel):
    """搜索已有场地请求"""
    court_id: Optional[int] = Field(None, ge=0, le=1000)
    start_date: Optional[date] = None
    start_time: Optional[time] = None
    end_time: Optional[time] = None

class SearchOwnedResponse(BaseModel):
    """搜索已有场地响应"""
    # 返回结果应为多个
    owned_user_name: str = Field(..., min_length=2, max_length=50)
    court_id: int = Field(..., ge=0, le=1000)
    start_date: date
    start_time: time
    end_time: time

class PostWantedRequest(BaseModel):
    """发布需求请求"""
    court_id: int = Field(..., ge=0, le=1000)
    start_date: date
    start_time: time
    end_time: time

class UpdateWantedRequest(BaseModel):
    """更新需求请求"""
    court_id: int = Field(..., ge=0, le=1000)
    start_date: date
    start_time: time
    end_time: time

class SearchWantedRequest(BaseModel):
    """搜索需求请求"""
    court_id: Optional[int] = Field(None, ge=0, le=1000)
    start_date: Optional[date] = None
    start_time: Optional[time] = None
    end_time: Optional[time] = None

class SearchWantedResponse(BaseModel):
    """搜索需求响应"""
    # 返回结果应为多个
    wanted_user_name: str = Field(..., min_length=2, max_length=50)
    court_id: int = Field(..., ge=0, le=1000)
    start_date: date
    start_time: time
    end_time: time