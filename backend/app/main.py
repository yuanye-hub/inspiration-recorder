from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

from . import models, schemas, crud
from .database import engine, get_db
from .ai_helper import AIHelper

# 创建数据库表
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="灵感记录 API",
    description="用于记录和管理创作灵感的智能系统",
    version="1.0.0"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "欢迎使用灵感记录 API", "docs": "/docs"}

@app.post("/api/inspirations/", response_model=schemas.InspirationResponse)
def create_inspiration(
    inspiration: schemas.InspirationCreate,
    db: Session = Depends(get_db)
):
    """创建新灵感"""
    return crud.create_inspiration(db=db, inspiration=inspiration)

@app.get("/api/inspirations/", response_model=List[schemas.InspirationResponse])
def read_inspirations(
    skip: int = 0,
    limit: int = 100,
    type: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """获取灵感列表"""
    inspirations = crud.get_inspirations(
        db=db, skip=skip, limit=limit, type=type, search=search
    )
    return inspirations

@app.get("/api/inspirations/{inspiration_id}", response_model=schemas.InspirationResponse)
def read_inspiration(inspiration_id: int, db: Session = Depends(get_db)):
    """获取单个灵感"""
    db_inspiration = crud.get_inspiration(db=db, inspiration_id=inspiration_id)
    if db_inspiration is None:
        raise HTTPException(status_code=404, detail="灵感不存在")
    return db_inspiration

@app.put("/api/inspirations/{inspiration_id}", response_model=schemas.InspirationResponse)
def update_inspiration(
    inspiration_id: int,
    inspiration: schemas.InspirationUpdate,
    db: Session = Depends(get_db)
):
    """更新灵感"""
    db_inspiration = crud.update_inspiration(db=db, inspiration_id=inspiration_id, inspiration=inspiration)
    if db_inspiration is None:
        raise HTTPException(status_code=404, detail="灵感不存在")
    return db_inspiration

@app.delete("/api/inspirations/{inspiration_id}")
def delete_inspiration(inspiration_id: int, db: Session = Depends(get_db)):
    """删除灵感"""
    success = crud.delete_inspiration(db=db, inspiration_id=inspiration_id)
    if not success:
        raise HTTPException(status_code=404, detail="灵感不存在")
    return {"message": "删除成功"}

@app.get("/api/types/")
def get_types():
    """获取所有灵感类型"""
    return {
        "types": [
            {"value": "background", "label": "背景设定"},
            {"value": "character", "label": "人设"},
            {"value": "quote", "label": "金句"},
            {"value": "plot", "label": "情节"},
            {"value": "scene", "label": "场景"},
            {"value": "dialogue", "label": "对话"},
            {"value": "other", "label": "其他"}
        ]
    }

@app.post("/api/ai/suggest-type/")
def suggest_type(data: dict):
    """AI建议灵感类型"""
    title = data.get("title", "")
    content = data.get("content", "")
    suggested = AIHelper.suggest_type(title, content)
    return {"suggested_type": suggested}

@app.post("/api/ai/generate-tags/")
def generate_tags(data: dict):
    """AI自动生成标签"""
    title = data.get("title", "")
    content = data.get("content", "")
    inspiration_type = data.get("type", "other")
    tags = AIHelper.auto_generate_tags(title, content, inspiration_type)
    return {"tags": tags}

@app.post("/api/ai/expand-content/")
def expand_content(data: dict):
    """AI扩写内容"""
    title = data.get("title", "")
    content = data.get("content", "")
    inspiration_type = data.get("type", "other")

    if not content:
        raise HTTPException(status_code=400, detail="内容不能为空")

    # 使用Claude API进行智能扩写
    expanded = AIHelper.expand_content_with_ai(title, content, inspiration_type)
    return {"expanded_content": expanded}
