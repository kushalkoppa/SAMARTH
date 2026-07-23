import enum
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from .database import Base


class DeliveryStatus(str, enum.Enum):
    PLANNED = "PLANNED"
    IN_PROGRESS = "IN_PROGRESS"
    DELIVERED = "DELIVERED"
    ON_HOLD = "ON_HOLD"
    CANCELLED = "CANCELLED"


class Organization(Base):
    __tablename__ = "organizations"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(256), unique=True, nullable=False)
    org_type = Column(String(64), nullable=False)
    country = Column(String(64), default="India")
    created_at = Column(DateTime, default=datetime.utcnow)
    programs = relationship("Program", back_populates="owner")


class Program(Base):
    __tablename__ = "programs"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(256), nullable=False)
    code = Column(String(64), unique=True, nullable=False)
    description = Column(Text, default="")
    organization_id = Column(Integer, ForeignKey("organizations.id"))
    start_date = Column(DateTime, nullable=True)
    end_date = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    owner = relationship("Organization", back_populates="programs")
    projects = relationship("Project", back_populates="program")


class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(256), nullable=False)
    program_id = Column(Integer, ForeignKey("programs.id"))
    description = Column(Text, default="")
    created_at = Column(DateTime, default=datetime.utcnow)
    program = relationship("Program", back_populates="projects")
    service_requests = relationship("ServiceRequest", back_populates="project")


class ServiceRequest(Base):
    __tablename__ = "service_requests"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(256), nullable=False)
    project_id = Column(Integer, ForeignKey("projects.id"))
    description = Column(Text, default="")
    delivery_status = Column(Enum(DeliveryStatus), default=DeliveryStatus.PLANNED)
    planned_hours = Column(Float, default=0.0)
    actual_hours = Column(Float, default=0.0)
    labour_cost = Column(Float, default=0.0)
    tool_cost = Column(Float, default=0.0)
    cloud_cost = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    project = relationship("Project", back_populates="service_requests")
    work_packages = relationship("WorkPackage", back_populates="service_request")
    artifacts = relationship("Artifact", back_populates="service_request")

    @property
    def total_cost(self):
        return self.labour_cost + self.tool_cost + self.cloud_cost

    @property
    def remaining_hours(self):
        return max(0.0, self.planned_hours - self.actual_hours)


class WorkPackage(Base):
    __tablename__ = "work_packages"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(256), nullable=False)
    service_request_id = Column(Integer, ForeignKey("service_requests.id"))
    planned_hours = Column(Float, default=0.0)
    actual_hours = Column(Float, default=0.0)
    progress_percent = Column(Float, default=0.0)
    created_at = Column(DateTime, default=datetime.utcnow)
    service_request = relationship("ServiceRequest", back_populates="work_packages")
    effort_entries = relationship("EffortEntry", back_populates="work_package")


class EffortEntry(Base):
    __tablename__ = "effort_entries"
    id = Column(Integer, primary_key=True, index=True)
    work_package_id = Column(Integer, ForeignKey("work_packages.id"))
    engineer_name = Column(String(128), nullable=False)
    date = Column(DateTime, nullable=False)
    hours = Column(Float, nullable=False)
    description = Column(Text, default="")
    created_at = Column(DateTime, default=datetime.utcnow)
    work_package = relationship("WorkPackage", back_populates="effort_entries")


class Artifact(Base):
    __tablename__ = "artifacts"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(256), nullable=False)
    artifact_type = Column(String(64), nullable=False)
    version = Column(String(32), default="1.0.0")
    service_request_id = Column(Integer, ForeignKey("service_requests.id"), nullable=True)
    file_path = Column(String(512), default="")
    checksum = Column(String(128), default="")
    created_at = Column(DateTime, default=datetime.utcnow)
    service_request = relationship("ServiceRequest", back_populates="artifacts")
