from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from .. import crud, schemas

router = APIRouter(prefix="/artifacts", tags=["artifacts"])


@router.get("/", response_model=List[schemas.ArtifactOut])
def list_artifacts(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_artifacts(db, skip=skip, limit=limit)


@router.post("/", response_model=schemas.ArtifactOut, status_code=201)
def create_artifact(artifact: schemas.ArtifactCreate, db: Session = Depends(get_db)):
    return crud.create_artifact(db, artifact)


@router.get("/{artifact_id}", response_model=schemas.ArtifactOut)
def get_artifact(artifact_id: int, db: Session = Depends(get_db)):
    obj = crud.get_artifact(db, artifact_id)
    if not obj:
        raise HTTPException(404, "Artifact not found")
    return obj


@router.put("/{artifact_id}", response_model=schemas.ArtifactOut)
def update_artifact(artifact_id: int, artifact: schemas.ArtifactCreate, db: Session = Depends(get_db)):
    obj = crud.update_artifact(db, artifact_id, artifact)
    if not obj:
        raise HTTPException(404, "Artifact not found")
    return obj


@router.delete("/{artifact_id}")
def delete_artifact(artifact_id: int, db: Session = Depends(get_db)):
    obj = crud.delete_artifact(db, artifact_id)
    if not obj:
        raise HTTPException(404, "Artifact not found")
    return {"ok": True}
