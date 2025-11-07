from pydantic import BaseModel,Field
from datetime import time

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