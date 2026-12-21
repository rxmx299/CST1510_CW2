import pandas as pd

from app_model.repository_analytics import RepositoryAnalytics
from app_model.repository_record import RepositoryRecord
from app_model.db import connect_database
from app_model.records import ensure_records_table, count_records, delete_record


def sample_data():
    return pd.DataFrame({
        "repository": ["repo1", "repo2", "repo3", "repo4"],
        "sector": ["AI", "AI", "AI", "IT"],
        "language": ["Python", "Python", "Go", "Java"],
        "stars": [100, 300, 200, 900],
        "forks": [5, 15, 10, 20]
    })


def test_sector_analytics():
    analytics = RepositoryAnalytics(sample_data(), "AI")

    assert analytics.count_repositories() == 3
    assert analytics.average_stars() == 200
    assert analytics.total_forks() == 30
    assert analytics.top_repositories().iloc[0]["repository"] == "repo2"


def test_filter_repositories():
    analytics = RepositoryAnalytics(sample_data(), "AI")
    analytics.filter_repositories("Python", 150)

    assert analytics.count_repositories() == 1


def test_no_matching_repositories():
    analytics = RepositoryAnalytics(sample_data(), "AI")
    analytics.filter_repositories("Python", 1000)

    assert analytics.count_repositories() == 0
    assert analytics.average_stars() == 0

def sample_record():
    return {
        "repository": "test/repo",
        "sector": "AI",
        "stars": 100,
        "forks": 5,
        "open_issues": 2
    }


def test_valid_record():
    record = RepositoryRecord(sample_record())
    assert record.validate()[0] is True


def test_empty_repository():
    values = sample_record()
    values["repository"] = ""
    record = RepositoryRecord(values)
    assert record.validate()[0] is False


def test_invalid_sector():
    values = sample_record()
    values["sector"] = "Business"
    record = RepositoryRecord(values)
    assert record.validate()[0] is False


def test_negative_stars():
    values = sample_record()
    values["stars"] = -10
    record = RepositoryRecord(values)
    assert record.validate()[0] is False


def test_decimal_forks():
    values = sample_record()
    values["forks"] = 2.5
    record = RepositoryRecord(values)
    assert record.validate()[0] is False

def test_automatic_data_loading(tmp_path):
    csv_path = tmp_path / "repositories.csv"
    sample_data().to_csv(csv_path, index=False)

    conn = connect_database(tmp_path / "test.db")

    ensure_records_table(conn, csv_path)
    assert count_records(conn) == 4

    delete_record(conn, 1)

    ensure_records_table(conn, csv_path)
    assert count_records(conn) == 3

    conn.close()