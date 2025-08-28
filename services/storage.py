from db.session import SessionLocal, engine, Base
from db.models import Analysis
import uuid, json

def init_db():
    Base.metadata.create_all(bind=engine)

def save_result(user_id, filename, result_dict, session=None):
    close = False
    if session is None:
        session = SessionLocal()
        close = True
    try:
        a = Analysis(id=str(uuid.uuid4()), user_id=user_id, filename=filename, result_json=json.dumps(result_dict))
        session.add(a)
        session.commit()
        return a.id
    finally:
        if close:
            session.close()
