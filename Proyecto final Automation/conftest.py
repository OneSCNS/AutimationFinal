import pytest

@pytest.fixture
def posts_data():
    return {
        "title": "Mi primer posteo",
        "body": "Contenido referente a mi primer posteo",
        "userId": 1
    }


@pytest.fixture
def users_data():
    return{
        "name": "matias castro",
        "username":"matiascastro",
        "email":"matias@gmail.com",
    }


def pytest_html_report_title(report):
    report.title = "API JSONPLACEHOLDER - POST"