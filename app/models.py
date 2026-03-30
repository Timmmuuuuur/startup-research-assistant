from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Startup(Base):
    __tablename__ = "startups"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    description = Column(Text)
    founded_date = Column(String, nullable=True)
    location = Column(String)
    industry = Column(String)
    team_size = Column(Integer, nullable=True)
    social_media = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow) 