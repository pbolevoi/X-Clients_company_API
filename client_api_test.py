import requests
import pytest
from company_service import CompanyService

URL = 'https://x-clients-be.inzhenerka-cloud.ru/company'


def test_get_list():
    response = requests.get(URL)
    company_list = response.json()
    content_type = response.headers.get('content-type')

    assert response.status_code == 200
    assert content_type != None
    assert content_type == 'application/json; charset=utf-8'
    assert len(company_list) > 0


def test_activ_companys_only(service: CompanyService):
    full_company_list = service.get_companies()
    counter_not_active = 0
    for company in full_company_list:
        if not company.get('isActive'):
            counter_not_active += 1

    active_only = service.get_companies(True)
    assert len(active_only) + counter_not_active == len(full_company_list)
    for company in active_only:
        assert company.get('isActive')


def test_creat_new_company_401():
    body = {
        'name': 'Big boys',
        'description': 'big toys'
    }
    response = requests.post(URL, body)
    assert response.status_code == 401
    assert response.json().get('message') == 'Unauthorized'


def test_creat_new_company(service: CompanyService):
    new_company_id, status_code = service.create_company(
        'Big boys', 'big toys')
    assert status_code == 201
    assert new_company_id != None


def test_creat_new_company_without_desc(service: CompanyService):
    new_company_id, status_code = service.create_company('Big boys')
    assert status_code == 201
    assert new_company_id != None


@pytest.mark.xfail(reason='Code 500, должен был вернуть 400')
def test_creat_new_company_without_name(service: CompanyService):
    token = service.get_token('leyla', 'water-fairy')
    body = {
        'description': 'boys',
    }
    headers = {
        'x-client-token': token
    }
    response = requests.post(URL, json=body, headers=headers)
    assert response.status_code == 400
    assert response.json().get('id') == None


def test_delete_company(service: CompanyService):
    comany_id = service.create_company('Delete company', 'im be deleted')[0]
    deleted, status_code = service.delete_by_id(comany_id)
    assert deleted.get('id') == comany_id
    assert status_code == 200
