from sqlalchemy import Column, Integer, String, DateTime, Boolean
from sqlalchemy.orm import relationship
from app.database import Base
from datetime import datetime

class User(Base):
    __tablename__ =  "users"

    id = Column(Integer, primary_key=True, index=True)

    # TODO: 过度设计, 个人项目不需要这么多约束
    email = Column(
        String(255), 
        unique=True,
        nullable=False,
        index=True)
    
    
    