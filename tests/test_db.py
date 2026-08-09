from job_scraper.db.models.vacancy import Vacancy

def test_insert_and_read_vacancy(db_session):
    v = Vacancy(external_id="abc123", company="ABN AMRO", salary=5000,
                description="test", city="Amsterdam")
    db_session.add(v)
    db_session.commit()

    result = db_session.query(Vacancy).filter_by(external_id="abc123").first()
    assert result.company == "ABN AMRO"
    assert result.city == "Amsterdam"