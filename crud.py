from sqlalchemy.orm import Session
from sqlalchemy import or_, extract
from datetime import date, timedelta
import models, schemas, auth


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserModel):
    hashed_password = auth.get_password_hash(user.password)
    new_user = models.User(
        username=user.username,
        email=user.email,
        password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

def update_avatar(db: Session, email: str, url: str):
    user = get_user_by_email(db, email)
    user.avatar = url
    db.commit()
    return user

def confirm_email(db: Session, email: str):
    user = get_user_by_email(db, email)
    user.confirmed = True
    db.commit()


def get_contact(db: Session, contact_id: int, user: models.User):
    return db.query(models.Contact).filter(models.Contact.id == contact_id, models.Contact.user_id == user.id).first()

def get_contacts(db: Session, user: models.User, skip: int = 0, limit: int = 100, 
                 name: str = None, last_name: str = None, email: str = None):
    query = db.query(models.Contact).filter(models.Contact.user_id == user.id)
    if name:
        query = query.filter(models.Contact.first_name.ilike(f"%{name}%"))
    if last_name:
        query = query.filter(models.Contact.last_name.ilike(f"%{last_name}%"))
    if email:
        query = query.filter(models.Contact.email.ilike(f"%{email}%"))
    return query.offset(skip).limit(limit).all()

def create_contact(db: Session, contact: schemas.ContactCreate, user: models.User):
    db_contact = models.Contact(**contact.dict(), user_id=user.id)
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact

def update_contact(db: Session, contact_id: int, contact_data: schemas.ContactCreate, user: models.User):
    db_contact = get_contact(db, contact_id, user)
    if db_contact:
        for key, value in contact_data.dict().items():
            setattr(db_contact, key, value)
        db.commit()
        db.refresh(db_contact)
    return db_contact

def delete_contact(db: Session, contact_id: int, user: models.User):
    db_contact = get_contact(db, contact_id, user)
    if db_contact:
        db.delete(db_contact)
        db.commit()
    return db_contact

def get_upcoming_birthdays(db: Session, user: models.User):
    today = date.today()
    seven_days_later = today + timedelta(days=7)
    return db.query(models.Contact).filter(
        models.Contact.user_id == user.id,
        or_(
            extract('month', models.Contact.birthday) == today.month,
            extract('month', models.Contact.birthday) == seven_days_later.month
        )
    ).all()