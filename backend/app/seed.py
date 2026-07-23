"""Seed script: creates two OEM programs and three engineering service requests."""
import os
import sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app.database import SessionLocal, engine, Base
from app import models

Base.metadata.create_all(bind=engine)


def seed():
    db = SessionLocal()
    try:
        if db.query(models.Organization).count() > 0:
            print("Database already seeded.")
            return

        tata = models.Organization(name="Tata Motors Ltd", org_type="OEM", country="India")
        mahindra = models.Organization(name="Mahindra & Mahindra Ltd", org_type="OEM", country="India")
        kpit = models.Organization(name="KPIT Technologies", org_type="PROVIDER", country="India")
        db.add_all([tata, mahindra, kpit])
        db.flush()

        tata_ev = models.Program(
            name="Tata Nexon EV Gen-3 Certification",
            code="TATA-NEX-EV-G3",
            description="Full-vehicle virtual homologation for Nexon EV Gen-3 under AIS-038 Rev 2",
            organization_id=tata.id,
            start_date=datetime(2024, 1, 1),
            end_date=datetime(2025, 6, 30),
        )
        mahindra_be = models.Program(
            name="Mahindra BE.07 Regulatory Clearance",
            code="MHN-BE07-REG",
            description="Virtual crash, NVH and emissions testing programme for BE.07 SUV",
            organization_id=mahindra.id,
            start_date=datetime(2024, 3, 1),
            end_date=datetime(2025, 9, 30),
        )
        db.add_all([tata_ev, mahindra_be])
        db.flush()

        tata_proj = models.Project(
            name="AIS-038 Crash Virtual Assessment",
            program_id=tata_ev.id,
            description="LS-DYNA full-vehicle crash simulation package",
        )
        mahindra_proj = models.Project(
            name="BE.07 NVH Simulation",
            program_id=mahindra_be.id,
            description="Acoustic & vibration FE models for BE.07",
        )
        db.add_all([tata_proj, mahindra_proj])
        db.flush()

        sr1 = models.ServiceRequest(
            title="Full-Vehicle Frontal Impact Simulation — 64 km/h ODB",
            project_id=tata_proj.id,
            description="LS-DYNA 64 km/h offset deformable barrier crash simulation per AIS-038",
            delivery_status=models.DeliveryStatus.IN_PROGRESS,
            planned_hours=320.0,
            actual_hours=210.0,
            labour_cost=840000.0,
            tool_cost=120000.0,
            cloud_cost=45000.0,
        )
        sr2 = models.ServiceRequest(
            title="Side-Impact Pole Test — 32 km/h",
            project_id=tata_proj.id,
            description="Virtual pole-impact at 32 km/h with MDB as per AIS-038 Rev 2",
            delivery_status=models.DeliveryStatus.PLANNED,
            planned_hours=160.0,
            actual_hours=0.0,
            labour_cost=0.0,
            tool_cost=0.0,
            cloud_cost=0.0,
        )
        sr3 = models.ServiceRequest(
            title="BE.07 Road Noise Transfer Function Analysis",
            project_id=mahindra_proj.id,
            description="FRF-based road noise simulation using Abaqus/OptiStruct",
            delivery_status=models.DeliveryStatus.IN_PROGRESS,
            planned_hours=240.0,
            actual_hours=90.0,
            labour_cost=360000.0,
            tool_cost=85000.0,
            cloud_cost=28000.0,
        )
        db.add_all([sr1, sr2, sr3])
        db.flush()

        wp1 = models.WorkPackage(
            name="Pre-processing & Mesh Quality",
            service_request_id=sr1.id,
            planned_hours=80.0,
            actual_hours=80.0,
            progress_percent=100.0,
        )
        wp2 = models.WorkPackage(
            name="Simulation Runs (HPC)",
            service_request_id=sr1.id,
            planned_hours=160.0,
            actual_hours=100.0,
            progress_percent=62.5,
        )
        wp3 = models.WorkPackage(
            name="Post-processing & Report",
            service_request_id=sr1.id,
            planned_hours=80.0,
            actual_hours=30.0,
            progress_percent=37.5,
        )
        db.add_all([wp1, wp2, wp3])
        db.flush()

        a1 = models.Artifact(
            name="Nexon-EV-G3_ODB64_v2.3.key",
            artifact_type="MODEL",
            version="2.3",
            service_request_id=sr1.id,
            file_path="artifacts/tata/nexon/crash/Nexon-EV-G3_ODB64_v2.3.key",
            checksum="sha256:ab12cd34ef56",
        )
        a2 = models.Artifact(
            name="AIS038_ODB_Interim_Report_v1.pdf",
            artifact_type="REPORT",
            version="1.0",
            service_request_id=sr1.id,
            file_path="artifacts/tata/nexon/reports/AIS038_ODB_Interim_Report_v1.pdf",
            checksum="sha256:feed1234cafe",
        )
        a3 = models.Artifact(
            name="BE07_RoadNoise_FRF_v1.op2",
            artifact_type="DATA",
            version="1.0",
            service_request_id=sr3.id,
            file_path="artifacts/mahindra/be07/nhv/BE07_RoadNoise_FRF_v1.op2",
            checksum="sha256:deadbeef0001",
        )
        db.add_all([a1, a2, a3])
        db.commit()
        print("Database seeded successfully.")
    except Exception as exc:
        db.rollback()
        raise exc
    finally:
        db.close()


if __name__ == "__main__":
    seed()
