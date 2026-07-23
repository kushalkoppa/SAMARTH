from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/programs", tags=["programs"])


@router.get("/", response_model=List[schemas.ProgramOut])
def list_programs(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_programs(db, skip=skip, limit=limit)


@router.post("/", response_model=schemas.ProgramOut, status_code=201)
def create_program(program: schemas.ProgramCreate, db: Session = Depends(get_db)):
    return crud.create_program(db, program)


@router.get("/{program_id}", response_model=schemas.ProgramOut)
def get_program(program_id: int, db: Session = Depends(get_db)):
    obj = crud.get_program(db, program_id)
    if not obj:
        raise HTTPException(404, "Program not found")
    return obj


@router.put("/{program_id}", response_model=schemas.ProgramOut)
def update_program(program_id: int, program: schemas.ProgramCreate, db: Session = Depends(get_db)):
    obj = crud.update_program(db, program_id, program)
    if not obj:
        raise HTTPException(404, "Program not found")
    return obj


@router.delete("/{program_id}")
def delete_program(program_id: int, db: Session = Depends(get_db)):
    obj = crud.delete_program(db, program_id)
    if not obj:
        raise HTTPException(404, "Program not found")
    return {"ok": True}
