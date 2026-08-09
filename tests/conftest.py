import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from job_scraper.db.engine import Base
from job_scraper.db.models.vacancy import Vacancy  # import so Base.metadata knows about it

@pytest.fixture
def db_session():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(bind=engine)
    TestSessionLocal = sessionmaker(bind=engine)
    session = TestSessionLocal()
    yield session
    session.close()