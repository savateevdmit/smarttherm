from sqlalchemy.orm import Session
from sqlalchemy import select, func

from app.db import Base, engine
from app.models import Admin, Question, Answer
from app.security import hash_password


DEMO_ADMIN_LOGIN = "admin"
DEMO_ADMIN_PASSWORD = "admin12345"


def init_demo_data(db: Session) -> None:
    """
    Creates schema and inserts 1 admin + 1 question+answer if empty.
    """
    Base.metadata.create_all(bind=engine)

    admins_count = db.scalar(select(func.count()).select_from(Admin)) or 0
    if admins_count == 0:
        db.add(Admin(username=DEMO_ADMIN_LOGIN, password_hash=hash_password(DEMO_ADMIN_PASSWORD), role="admin"))
        db.commit()

    q_count = db.scalar(select(func.count()).select_from(Question)) or 0
    if q_count == 0:
        q = Question(
            text="Демо-вопрос: как добавить новую запись в базу знаний?",
            tags="демо,справка",
            embedding=None,
        )
        db.add(q)
        db.commit()
        db.refresh(q)

        a = Answer(
            question_id=q.id,
            text="Это демо-режим: приложение запущено без .env и использует локальную SQLite. "
                 "Создайте .env, чтобы подключиться к MySQL.",
            visual_path=None,
        )
        db.add(a)
        db.commit()