from sqlalchemy import Column, String, Integer, Text
from datababse import Base

class Blog(Base):
    __tablename__ = 'blogs'
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(50))
    content = Column(Text)

