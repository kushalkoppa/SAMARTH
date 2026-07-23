from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/effort-entries", tags=["effort-entries"])


@router.get("/", response_model=List[schemas.EffortEntryOut])
def list_effort_entries(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_effort_entries(db, skip=skip, limit=limit)


@router.post("/", response_model=schemas.EffortEntryOut, status_code=201)
def create_effort_entry(ee: schemas.EffortEntryCreate, db: Session = Depends(get_db)):
    return crud.create_effort_entry(db, ee)


@router.get("/{ee_id}", response_model=schemas.EffortEntryOut)
def get_effort_entry(ee_id: int, db: Session = Depends(get_db)):
    obj = crud.get_effort_entry(db, ee_id)
    if not obj:
        raise HTTPException(404, "Effort entry not found")
    return obj


@router.put("/{ee_id}", response_model=schemas.EffortEntryOut)
def update_effort_entry(ee_id: int, ee: schemas.EffortEntryCreate, db: Session = Depends(get_db)):
    obj = crud.update_effort_entry(db, ee_id, ee)
    if not obj:
        raise HTTPException(404, "Effort entry not found")
    return obj


@router.delete("/{ee_id}")
def delete_effort_entry(ee_id: int, db: Session = Depends(get_db)):
    obj = crud.delete_effort_entry(db, ee_id)
    if not obj:
        raise HTTPException(404, "Effort entry not found")
    return {"ok": True}
