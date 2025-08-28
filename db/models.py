from sqlalchemy import Column, String, Text, DateTime, func
from db.session import Base

class Analysis(Base):
    __tablename__ = "analyses"
    id = Column(String, primary_key=True, index=True)
    user_id = Column(String, index=True)
    filename = Column(String)
    result_json = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
