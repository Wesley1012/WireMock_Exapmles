import requests
from wiremock.constants import Config

# Настройка базового URL для WireMock
Config.base_url = 'http://localhost:8080/__admin'


# Тестируемые функции для CRUD операций
class UserService:
    def __init__(self, base_url='http://localhost:8080'):
        self.base_url = base_url

    # GET
    def get_user(self, user_id):
        response = requests.get(f'{self.base_url}/users/{user_id}')
        response.raise_for_status()
        return response.json()

    # POST
    def create_user(self, user_data):
        response = requests.post(f'{self.base_url}/users', json=user_data)
        response.raise_for_status()
        return response.json()

    # UPDATE
    def update_user_put(self, user_id, user_data):
        response = requests.put(f'{self.base_url}/users/{user_id}', json=user_data)
        response.raise_for_status()
        return response.json()

    # PATCH
    def update_user_patch(self, user_id, partial_data):
        response = requests.patch(f'{self.base_url}/users/{user_id}', json=partial_data)
        response.raise_for_status()
        return response.json()

    # DELETE
    def delete_user(self, user_id):
        response = requests.delete(f'{self.base_url}/users/{user_id}')
        response.raise_for_status()
        return response.status_code == 204  # No Content

    # GET ALL USERS
    def get_all_users(self):
        response = requests.get(f'{self.base_url}/users')
        response.raise_for_status()
        return response.json()

    # Exceptions mock
    def get_user_with_error_handling(self, user_id):
        try:
            response = requests.get(f'{self.base_url}/users/{user_id}')
            response.raise_for_status()

            return response.json()

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                return {'error': 'User not found'}
            else:
                print(e)




