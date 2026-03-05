from sqlalchemy.orm import Session
from . import models, schemas
from typing import List, Optional

def create_inspiration(db: Session, inspiration: schemas.InspirationCreate):
    """创建新灵感"""
    db_inspiration = models.Inspiration(**inspiration.dict())
    db.add(db_inspiration)
    db.commit()
    db.refresh(db_inspiration)
    return db_inspiration

def get_inspiration(db: Session, inspiration_id: int):
    """获取单个灵感"""
    return db.query(models.Inspiration).filter(models.Inspiration.id == inspiration_id).first()

def get_inspirations(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    type: Optional[str] = None,
    search: Optional[str] = None
):
    """获取灵感列表，支持筛选和搜索"""
    query = db.query(models.Inspiration)

    if type:
        query = query.filter(models.Inspiration.type == type)

    if search:
        search_pattern = f"%{search}%"
        query = query.filter(
            (models.Inspiration.title.like(search_pattern)) |
            (models.Inspiration.content.like(search_pattern)) |
            (models.Inspiration.tags.like(search_pattern))
        )

    return query.order_by(models.Inspiration.created_at.desc()).offset(skip).limit(limit).all()

def update_inspiration(db: Session, inspiration_id: int, inspiration: schemas.InspirationUpdate):
    """更新灵感"""
    db_inspiration = get_inspiration(db, inspiration_id)
    if db_inspiration:
        update_data = inspiration.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_inspiration, key, value)
        db.commit()
        db.refresh(db_inspiration)
    return db_inspiration

def delete_inspiration(db: Session, inspiration_id: int):
    """删除灵感"""
    db_inspiration = get_inspiration(db, inspiration_id)
    if db_inspiration:
        db.delete(db_inspiration)
        db.commit()
        return True
    return False
