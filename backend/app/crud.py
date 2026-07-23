from sqlalchemy.orm import Session
from . import models, schemas


# --- Organizations ---
def get_organizations(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Organization).offset(skip).limit(limit).all()


def get_organization(db: Session, org_id: int):
    return db.query(models.Organization).filter(models.Organization.id == org_id).first()


def create_organization(db: Session, org: schemas.OrganizationCreate):
    db_org = models.Organization(**org.model_dump())
    db.add(db_org)
    db.commit()
    db.refresh(db_org)
    return db_org


def update_organization(db: Session, org_id: int, org: schemas.OrganizationCreate):
    db_org = get_organization(db, org_id)
    if not db_org:
        return None
    for k, v in org.model_dump().items():
        setattr(db_org, k, v)
    db.commit()
    db.refresh(db_org)
    return db_org


def delete_organization(db: Session, org_id: int):
    db_org = get_organization(db, org_id)
    if db_org:
        db.delete(db_org)
        db.commit()
    return db_org


# --- Programs ---
def get_programs(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Program).offset(skip).limit(limit).all()


def get_program(db: Session, program_id: int):
    return db.query(models.Program).filter(models.Program.id == program_id).first()


def create_program(db: Session, program: schemas.ProgramCreate):
    db_prog = models.Program(**program.model_dump())
    db.add(db_prog)
    db.commit()
    db.refresh(db_prog)
    return db_prog


def update_program(db: Session, program_id: int, program: schemas.ProgramCreate):
    db_prog = get_program(db, program_id)
    if not db_prog:
        return None
    for k, v in program.model_dump().items():
        setattr(db_prog, k, v)
    db.commit()
    db.refresh(db_prog)
    return db_prog


def delete_program(db: Session, program_id: int):
    db_prog = get_program(db, program_id)
    if db_prog:
        db.delete(db_prog)
        db.commit()
    return db_prog


# --- Projects ---
def get_projects(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Project).offset(skip).limit(limit).all()


def get_project(db: Session, project_id: int):
    return db.query(models.Project).filter(models.Project.id == project_id).first()


def create_project(db: Session, project: schemas.ProjectCreate):
    db_proj = models.Project(**project.model_dump())
    db.add(db_proj)
    db.commit()
    db.refresh(db_proj)
    return db_proj


def update_project(db: Session, project_id: int, project: schemas.ProjectCreate):
    db_proj = get_project(db, project_id)
    if not db_proj:
        return None
    for k, v in project.model_dump().items():
        setattr(db_proj, k, v)
    db.commit()
    db.refresh(db_proj)
    return db_proj


def delete_project(db: Session, project_id: int):
    db_proj = get_project(db, project_id)
    if db_proj:
        db.delete(db_proj)
        db.commit()
    return db_proj


# --- Service Requests ---
def get_service_requests(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.ServiceRequest).offset(skip).limit(limit).all()


def get_service_request(db: Session, sr_id: int):
    return db.query(models.ServiceRequest).filter(models.ServiceRequest.id == sr_id).first()


def create_service_request(db: Session, sr: schemas.ServiceRequestCreate):
    db_sr = models.ServiceRequest(**sr.model_dump())
    db.add(db_sr)
    db.commit()
    db.refresh(db_sr)
    return db_sr


def update_service_request(db: Session, sr_id: int, sr: schemas.ServiceRequestCreate):
    db_sr = get_service_request(db, sr_id)
    if not db_sr:
        return None
    for k, v in sr.model_dump().items():
        setattr(db_sr, k, v)
    db.commit()
    db.refresh(db_sr)
    return db_sr


def delete_service_request(db: Session, sr_id: int):
    db_sr = get_service_request(db, sr_id)
    if db_sr:
        db.delete(db_sr)
        db.commit()
    return db_sr


# --- Work Packages ---
def get_work_packages(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.WorkPackage).offset(skip).limit(limit).all()


def get_work_package(db: Session, wp_id: int):
    return db.query(models.WorkPackage).filter(models.WorkPackage.id == wp_id).first()


def create_work_package(db: Session, wp: schemas.WorkPackageCreate):
    db_wp = models.WorkPackage(**wp.model_dump())
    db.add(db_wp)
    db.commit()
    db.refresh(db_wp)
    return db_wp


def update_work_package(db: Session, wp_id: int, wp: schemas.WorkPackageCreate):
    db_wp = get_work_package(db, wp_id)
    if not db_wp:
        return None
    for k, v in wp.model_dump().items():
        setattr(db_wp, k, v)
    db.commit()
    db.refresh(db_wp)
    return db_wp


def delete_work_package(db: Session, wp_id: int):
    db_wp = get_work_package(db, wp_id)
    if db_wp:
        db.delete(db_wp)
        db.commit()
    return db_wp


# --- Effort Entries ---
def get_effort_entries(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.EffortEntry).offset(skip).limit(limit).all()


def get_effort_entry(db: Session, ee_id: int):
    return db.query(models.EffortEntry).filter(models.EffortEntry.id == ee_id).first()


def create_effort_entry(db: Session, ee: schemas.EffortEntryCreate):
    db_ee = models.EffortEntry(**ee.model_dump())
    db.add(db_ee)
    db.commit()
    db.refresh(db_ee)
    return db_ee


def update_effort_entry(db: Session, ee_id: int, ee: schemas.EffortEntryCreate):
    db_ee = get_effort_entry(db, ee_id)
    if not db_ee:
        return None
    for k, v in ee.model_dump().items():
        setattr(db_ee, k, v)
    db.commit()
    db.refresh(db_ee)
    return db_ee


def delete_effort_entry(db: Session, ee_id: int):
    db_ee = get_effort_entry(db, ee_id)
    if db_ee:
        db.delete(db_ee)
        db.commit()
    return db_ee


# --- Artifacts ---
def get_artifacts(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Artifact).offset(skip).limit(limit).all()


def get_artifact(db: Session, artifact_id: int):
    return db.query(models.Artifact).filter(models.Artifact.id == artifact_id).first()


def create_artifact(db: Session, artifact: schemas.ArtifactCreate):
    db_a = models.Artifact(**artifact.model_dump())
    db.add(db_a)
    db.commit()
    db.refresh(db_a)
    return db_a


def update_artifact(db: Session, artifact_id: int, artifact: schemas.ArtifactCreate):
    db_a = get_artifact(db, artifact_id)
    if not db_a:
        return None
    for k, v in artifact.model_dump().items():
        setattr(db_a, k, v)
    db.commit()
    db.refresh(db_a)
    return db_a


def delete_artifact(db: Session, artifact_id: int):
    db_a = get_artifact(db, artifact_id)
    if db_a:
        db.delete(db_a)
        db.commit()
    return db_a
