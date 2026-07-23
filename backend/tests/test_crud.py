import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base
from app import crud, schemas

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db():
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def org(db):
    return crud.create_organization(db, schemas.OrganizationCreate(
        name="Test OEM", org_type="OEM", country="India"
    ))


@pytest.fixture
def program(db, org):
    return crud.create_program(db, schemas.ProgramCreate(
        name="Test Program", code="TEST-001",
        description="Test", organization_id=org.id
    ))


@pytest.fixture
def project(db, program):
    return crud.create_project(db, schemas.ProjectCreate(
        name="Test Project", program_id=program.id
    ))


@pytest.fixture
def service_request(db, project):
    return crud.create_service_request(db, schemas.ServiceRequestCreate(
        title="Test SR", project_id=project.id,
        planned_hours=100.0, actual_hours=40.0,
        labour_cost=160000.0, tool_cost=20000.0, cloud_cost=6000.0
    ))


class TestOrganizationCRUD:
    def test_create(self, org):
        assert org.id is not None
        assert org.name == "Test OEM"

    def test_read(self, db, org):
        fetched = crud.get_organization(db, org.id)
        assert fetched.name == org.name

    def test_list(self, db, org):
        orgs = crud.get_organizations(db)
        assert len(orgs) >= 1

    def test_update(self, db, org):
        updated = crud.update_organization(db, org.id, schemas.OrganizationCreate(
            name="Updated OEM", org_type="OEM", country="India"
        ))
        assert updated.name == "Updated OEM"

    def test_delete(self, db, org):
        crud.delete_organization(db, org.id)
        assert crud.get_organization(db, org.id) is None


class TestProgramCRUD:
    def test_create(self, program):
        assert program.id is not None
        assert program.code == "TEST-001"

    def test_read(self, db, program):
        fetched = crud.get_program(db, program.id)
        assert fetched.code == "TEST-001"

    def test_update(self, db, program, org):
        updated = crud.update_program(db, program.id, schemas.ProgramCreate(
            name="Updated Prog", code="TEST-001",
            description="Updated", organization_id=org.id
        ))
        assert updated.name == "Updated Prog"

    def test_delete(self, db, program):
        crud.delete_program(db, program.id)
        assert crud.get_program(db, program.id) is None


class TestServiceRequestCRUD:
    def test_create(self, service_request):
        assert service_request.id is not None
        assert service_request.planned_hours == 100.0

    def test_total_cost(self, service_request):
        assert service_request.total_cost == 186000.0

    def test_remaining_hours(self, service_request):
        assert service_request.remaining_hours == 60.0

    def test_update(self, db, service_request, project):
        updated = crud.update_service_request(db, service_request.id, schemas.ServiceRequestCreate(
            title="Updated SR", project_id=project.id,
            planned_hours=200.0, actual_hours=100.0,
            labour_cost=400000.0, tool_cost=50000.0, cloud_cost=15000.0
        ))
        assert updated.planned_hours == 200.0
