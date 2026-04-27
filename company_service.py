import requests


class CompanyService():

    def __init__(self, token='') -> None:
        self.URL = 'https://x-clients-be.inzhenerka-cloud.ru/company'
        self.AUTH_URL = 'https://x-clients-be.inzhenerka-cloud.ru/auth/login'
        self.token = token

    def get_companies(self, active: bool = None) -> list[dict]:
        query_params = {}
        if active != None:
            query_params['active'] = active
        response = requests.get(self.URL, params=query_params)
        return response.json()

    def get_token(self, username='leyla', password='water-fairy') -> str:
        if self.token != '':
            return self.token
        body = {
            'username': username,
            'password': password
        }
        response = requests.post(self.AUTH_URL, json=body)
        resp_body = response.json()
        return resp_body.get('userToken')

    def create_company(self, name: str, desc: str = None) -> int:
        body = {
            'name': name,
        }
        if desc != None:
            body['description'] = desc
        headers = {
            'x-client-token': self.get_token()
        }
        response = requests.post(self.URL, json=body, headers=headers)
        return response.json().get('id'), response.status_code

    def delete_by_id(self, id: int) -> dict:
        headers = {
            'x-client-token': self.get_token()
        }
        response = requests.get(
            self.URL + '/delete/' + str(id), headers=headers)
        return response.json(), response.status_code
