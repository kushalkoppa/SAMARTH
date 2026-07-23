from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/organizations", tags=["organizations"])


@router.get("/", response_model=List[schemas.OrganizationOut])
def list_organizations(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_organizations(db, skip=skip, limit=limit)


@router.post("/", response_model=schemas.OrganizationOut, status_code=201)
def create_organization(org: schemas.OrganizationCreate, db: Session = Depends(get_db)):
    return crud.create_organization(db, org)


@router.get("/{org_id}", response_model=schemas.OrganizationOut)
def get_organization(org_id: int, db: Session = Depends(get_db)):
    obj = crud.get_organization(db, org_id)
    if not obj:
        raise HTTPException(404, "Organization not found")
    return obj


@router.put("/{org_id}", response_model=schemas.OrganizationOut)
def update_organization(org_id: int, org: schemas.OrganizationCreate, db: Session = Depends(get_db)):
    obj = crud.update_organization(db, org_id, org)
    if not obj:
        raise HTTPException(404, "Organization not found")
    return obj


@router.delete("/{org_id}")
def delete_organization(org_id: int, db: Session = Depends(get_db)):
    obj = crud.delete_organization(db, org_id)
    if not obj:
        raise HTTPException(404, "Organization not found")
    return {"ok": True}
