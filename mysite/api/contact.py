from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from mysite.database.db import get_db
from mysite.database.models import ContactRequest, ContactStatusChoices
from mysite.database.schema import ContactRequestCreate, ContactRequestResponse

router = APIRouter(prefix="/contacts", tags=["Contact Requests"])


@router.get("/", response_model=List[ContactRequestResponse])
def get_contacts(db: Session = Depends(get_db)):
    return db.query(ContactRequest).all()


@router.get("/{contact_id}", response_model=ContactRequestResponse)
def get_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = db.query(ContactRequest).filter(ContactRequest.id == contact_id).first()
    if not contact:
        raise HTTPException(status_code=404, detail="Contact request not found")
    return contact


@router.post("/", response_model=ContactRequestResponse, status_code=status.HTTP_201_CREATED)
def create_contact(data: ContactRequestCreate, db: Session = Depends(get_db)):
    contact = ContactRequest(**data.model_dump())
    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact


@router.patch("/{contact_id}/status", response_model=ContactRequestResponse)
def update_contact_status(contact_id: int, new_status: ContactStatusChoices, db: Session = Depends(get_db)):
    contact = db.query(ContactRequest).filter(ContactRequest.id == contact_id).first()
    if not contact:
        raise HTTPException(status_code=404, detail="Contact request not found")
    contact.status = new_status
    db.commit()
    db.refresh(contact)
    return contact


@router.delete("/{contact_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_contact(contact_id: int, db: Session = Depends(get_db)):
    contact = db.query(ContactRequest).filter(ContactRequest.id == contact_id).first()
    if not contact:
        raise HTTPException(status_code=404, detail="Contact request not found")
    db.delete(contact)
    db.commit()
