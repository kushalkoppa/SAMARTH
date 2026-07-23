from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel
from .models import DeliveryStatus


class OrganizationBase(BaseModel):
    name: str
    org_type: str
    country: str = "India"


class OrganizationCreate(OrganizationBase):
    pass


class OrganizationOut(OrganizationBase):
    id: int
    created_at: datetime
    model_config = {"from_attributes": True}


class ProgramBase(BaseModel):
    name: str
    code: str
    description: str = ""
    organization_id: int
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


class ProgramCreate(ProgramBase):
    pass


class ProgramOut(ProgramBase):
    id: int
    created_at: datetime
    model_config = {"from_attributes": True}


class ProjectBase(BaseModel):
    name: str
    program_id: int
    description: str = ""


class ProjectCreate(ProjectBase):
    pass


class ProjectOut(ProjectBase):
    id: int
    created_at: datetime
    model_config = {"from_attributes": True}


class WorkPackageBase(BaseModel):
    name: str
    service_request_id: int
    planned_hours: float = 0.0
    actual_hours: float = 0.0
    progress_percent: float = 0.0


class WorkPackageCreate(WorkPackageBase):
    pass


class WorkPackageOut(WorkPackageBase):
    id: int
    created_at: datetime
    model_config = {"from_attributes": True}


class EffortEntryBase(BaseModel):
    work_package_id: int
    engineer_name: str
    date: datetime
    hours: float
    description: str = ""


class EffortEntryCreate(EffortEntryBase):
    pass


class EffortEntryOut(EffortEntryBase):
    id: int
    created_at: datetime
    model_config = {"from_attributes": True}


class ArtifactBase(BaseModel):
    name: str
    artifact_type: str
    version: str = "1.0.0"
    service_request_id: Optional[int] = None
    file_path: str = ""
    checksum: str = ""


class ArtifactCreate(ArtifactBase):
    pass


class ArtifactOut(ArtifactBase):
    id: int
    created_at: datetime
    model_config = {"from_attributes": True}


class ServiceRequestBase(BaseModel):
    title: str
    project_id: int
    description: str = ""
    delivery_status: DeliveryStatus = DeliveryStatus.PLANNED
    planned_hours: float = 0.0
    actual_hours: float = 0.0
    labour_cost: float = 0.0
    tool_cost: float = 0.0
    cloud_cost: float = 0.0


class ServiceRequestCreate(ServiceRequestBase):
    pass


class ServiceRequestOut(ServiceRequestBase):
    id: int
    created_at: datetime
    total_cost: float
    remaining_hours: float
    work_packages: List[WorkPackageOut] = []
    artifacts: List[ArtifactOut] = []
    model_config = {"from_attributes": True}
