from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/service-requests", tags=["service-requests"])


@router.get("/", response_model=List[schemas.ServiceRequestOut])
def list_service_requests(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_service_requests(db, skip=skip, limit=limit)


@router.post("/", response_model=schemas.ServiceRequestOut, status_code=201)
def create_service_request(sr: schemas.ServiceRequestCreate, db: Session = Depends(get_db)):
    return crud.create_service_request(db, sr)


@router.get("/{sr_id}", response_model=schemas.ServiceRequestOut)
def get_service_request(sr_id: int, db: Session = Depends(get_db)):
    obj = crud.get_service_request(db, sr_id)
    if not obj:
        raise HTTPException(404, "Service request not found")
    return obj


@router.put("/{sr_id}", response_model=schemas.ServiceRequestOut)
def update_service_request(sr_id: int, sr: schemas.ServiceRequestCreate, db: Session = Depends(get_db)):
    obj = crud.update_service_request(db, sr_id, sr)
    if not obj:
        raise HTTPException(404, "Service request not found")
    return obj


@router.delete("/{sr_id}")
def delete_service_request(sr_id: int, db: Session = Depends(get_db)):
    obj = crud.delete_service_request(db, sr_id)
    if not obj:
        raise HTTPException(404, "Service request not found")
    return {"ok": True}
