import json
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app, Base, db, password_hash, User, Survey, Question, LogicRule

# In-memory SQLite database for fast, isolated testing
TEST_DATABASE_URL = "sqlite:///:memory:"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

# Enable foreign keys for SQLite test engine on connect at DBAPI level
@event.listens_for(test_engine, "connect")
def set_sqlite_pragma(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys=ON")
    cursor.close()

TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


@pytest.fixture(autouse=True)
def setup_database():
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def db_session():
    session = TestingSessionLocal()
    yield session
    session.rollback()
    session.close()


@pytest.fixture
def client(setup_database):
    def override_get_db():
        session = TestingSessionLocal()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


@pytest.fixture
def admin_user_and_token(client):
    register_res = client.post(
        "/api/auth/register",
        json={"email": "admin@example.com", "password": "securepassword123"},
    )
    assert register_res.status_code == 200
    token = register_res.json()["access_token"]
    
    # Elevate role to ADMIN in test db
    session = TestingSessionLocal()
    user = session.query(User).filter(User.email == "admin@example.com").first()
    user.role = "ADMIN"
    session.commit()
    session.close()
    
    # Re-login to get updated token with ADMIN claim if needed or use header
    login_res = client.post(
        "/api/auth/login",
        json={"email": "admin@example.com", "password": "securepassword123"},
    )
    admin_token = login_res.json()["access_token"]
    return {
        "email": "admin@example.com",
        "token": admin_token,
        "headers": {"Authorization": f"Bearer {admin_token}"},
    }


@pytest.fixture
def regular_user_and_token(client):
    register_res = client.post(
        "/api/auth/register",
        json={"email": "user@example.com", "password": "securepassword123"},
    )
    assert register_res.status_code == 200
    token = register_res.json()["access_token"]
    user_id = register_res.json()["user"]["id"]
    return {
        "id": user_id,
        "email": "user@example.com",
        "token": token,
        "headers": {"Authorization": f"Bearer {token}"},
    }
