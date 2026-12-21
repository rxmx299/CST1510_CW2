import pandas as pd

from app_model.repository_analytics import RepositoryAnalytics
from app_model.repository_record import RepositoryRecord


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