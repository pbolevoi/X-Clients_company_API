import pytest
from company_service import CompanyService


@pytest.fixture
def service() -> CompanyService:
    return CompanyService()
