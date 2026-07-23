from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/work-packages", tags=["work-packages"])


@router.get("/", response_model=List[schemas.WorkPackageOut])
def list_work_packages(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_work_packages(db, skip=skip, limit=limit)


@router.post("/", response_model=schemas.WorkPackageOut, status_code=201)
def create_work_package(wp: schemas.WorkPackageCreate, db: Session = Depends(get_db)):
    return crud.create_work_package(db, wp)


@router.get("/{wp_id}", response_model=schemas.WorkPackageOut)
def get_work_package(wp_id: int, db: Session = Depends(get_db)):
    obj = crud.get_work_package(db, wp_id)
    if not obj:
        raise HTTPException(404, "Work package not found")
    return obj


@router.put("/{wp_id}", response_model=schemas.WorkPackageOut)
def update_work_package(wp_id: int, wp: schemas.WorkPackageCreate, db: Session = Depends(get_db)):
    obj = crud.update_work_package(db, wp_id, wp)
    if not obj:
        raise HTTPException(404, "Work package not found")
    return obj


@router.delete("/{wp_id}")
def delete_work_package(wp_id: int, db: Session = Depends(get_db)):
    obj = crud.delete_work_package(db, wp_id)
    if not obj:
        raise HTTPException(404, "Work package not found")
    return {"ok": True}
