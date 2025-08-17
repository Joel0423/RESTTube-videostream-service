from sqlalchemy import Column, Integer, String, Text
from app.db_session import Base

class Video(Base):
    __tablename__ = 'videos'
    video_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True)
    title = Column(String(255))
    description = Column(Text)
    video_path = Column(String(255))
    thumbnail_path = Column(String(255))
