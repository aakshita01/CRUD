from sqlalchemy.orm import Session
from models import User

def create_user(db:Session, name: str, email: str):
    db_user = User(name = name, email = email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_users(db:Session):
    db_user = db.query(User).all()
    return db_user

def get_user_by_id(db:Session, id: int):
    db_user = db.query(User).filter(User.id == id).first()
    if not db_user:
        print("user not found")
        return None
    return db_user

def update_user(db:Session, id:int, name:str = None, email:str = None):
    db_user = db.query(User).filter(User.id == id).first()
    if not db_user:
        return None
    if name is not None:
        db_user.name = name
    if email is not None:
        db_user.email = email
    db.commit()
    db.refresh(db_user)
    # print(db_user.id, db_user.name, db_user.email)
    return db_user

def delete_user(db:Session, id: int ):
    db_user = db.query(User).filter(User.id == id).first()
    if not db_user:
        return None
    db.delete(db_user)
    db.commit()
    return True