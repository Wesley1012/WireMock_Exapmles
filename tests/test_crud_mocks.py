import pytest
from wiremock.client import *
from mock_api import UserService

@pytest.mark.usefixtures("setup_method")
class TestCRUDMocks:

    user_service = UserService()

    # Создание пользователя
    def test_create_user(self):
        mapping = Mapping(
            request=MappingRequest(
                method=HttpMethods.POST,
                url='/users'
            ),
            response=MappingResponse(
                status=201,
                json_body={
                    'id': 1,
                    'name': 'Ivan Luzin',
                    'email': 'Ivan@example.com',
                    'status': 'created'
                }
            )
        )

        Mappings.create_mapping(mapping)

        user_data = {
            'name': 'Ivan Luzin',
            'email': 'Ivan@example.com'
        }

        result = self.user_service.create_user(user_data)

        assert result['id'] == 1
        assert result['name'] == 'Ivan Luzin'
        assert result['status'] == 'created'


    # Получение пользователя
    def test_get_user(self):
        mapping = Mapping(
            request=MappingRequest(
                method=HttpMethods.GET,
                url='/users/1'
            ),
            response=MappingResponse(
                status=200,
                json_body={
                    'id': 1,
                    'name': 'Ivan Luzin',
                    'email': 'Ivan@example.com',
                    'active': True
                }
            )
        )

        Mappings.create_mapping(mapping)

        user = self.user_service.get_user(1)

        assert user['id'] == 1
        assert user['name'] == 'Ivan Luzin'
        assert user['active'] == True

    # Полное обновление пользователя
    def test_update_user_put(self):
        mapping = Mapping(
            request=MappingRequest(
                method=HttpMethods.PUT,
                url='/users/1'
            ),
            response=MappingResponse(
                status=200,
                json_body={
                    'id': 1,
                    'name': 'Ivan Luzin',  # Обновленное имя
                    'email': 'LuzinIvan@example.com',  # Обновленный email
                    'active': True,
                    'updated': True
                }
            )
        )

        Mappings.create_mapping(mapping)

        updated_data = {
            'name': 'Ivan Luzin',
            'email': 'LuzinIvan@example.com',
            'active': True
        }

        result = self.user_service.update_user_put(1, updated_data)

        assert result['id'] == 1
        assert result['name'] == 'Ivan Luzin'
        assert result['email'] == 'LuzinIvan@example.com'
        assert result['updated'] == True

    # Частичное обновление пользователя
    def test_update_user_patch(self):
        mapping = Mapping(
            request=MappingRequest(
                method=HttpMethods.PATCH,
                url='/users/1'
            ),
            response=MappingResponse(
                status=200,
                json_body={
                    'id': 1,
                    'name': 'Ivan Luzin',
                    'email': 'LuzinIvan@example.com',  # Email обновлен
                    'active': False,  # Статус обновлен
                    'updated_fields': ['email', 'active']
                }
            )
        )

        Mappings.create_mapping(mapping)

        partial_data = {
            'email': 'LuzinIvan@example.com',
            'active': False
        }

        result = self.user_service.update_user_patch(1, partial_data)

        assert result['id'] == 1
        assert result['email'] == 'LuzinIvan@example.com'
        assert result['active'] == False
        assert 'updated_fields' in result

    # Удаление пользователя
    def test_delete_user(self):
        mapping = Mapping(
            request=MappingRequest(
                method=HttpMethods.DELETE,
                url='/users/1'
            ),
            response=MappingResponse(status=204)
        )

        Mappings.create_mapping(mapping)

        result = self.user_service.delete_user(1)

        assert result == True  # Успешное удаление

    # Получение всех пользователей
    def test_get_all_users(self):
        mapping = Mapping(
            request=MappingRequest(
                method=HttpMethods.GET,
                url='/users'
            ),
            response=MappingResponse(
                status=200,
                json_body={
                    'users': [
                        {'id': 1, 'name': 'Ivan Luzin', 'email': 'Ivan@example.com'},
                        {'id': 2, 'name': 'Biba Othodov', 'email': 'Biba@example.com'},
                        {'id': 3, 'name': 'Boba Kamazov', 'email': 'Boba@example.com'}
                    ],
                    'total': 3,
                    'page': 1,
                    'per_page': 10
                }
            )
        )

        Mappings.create_mapping(mapping)

        result = self.user_service.get_all_users()

        assert result['total'] == 3
        assert len(result['users']) == 3
        assert result['users'][0]['name'] == 'Ivan Luzin'
        assert result['users'][1]['email'] == 'Biba@example.com'

@pytest.mark.usefixtures("setup_method")
class TestUserErrors:
    user_service = UserService()

    def test_user_not_found(self):
        mapping = Mapping(
            request=MappingRequest(
                method=HttpMethods.GET,
                url='/users/999'
            ),
            responce=MappingResponse(status=404)
        )

        Mappings.create_mapping(mapping)

        result = self.user_service.get_user_with_error_handling(501)
        assert result['error'] == 'User not found'


