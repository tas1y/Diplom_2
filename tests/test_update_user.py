import allure
from methods.user_methods import UserMethods
from data import ErrorMessages


@allure.feature("Обновление данных пользователя")
class TestUpdateUser:
    @allure.title("Обновление пользователя с авторизацией")
    @allure.description("Тест обновления данных пользователя с действительным токеном авторизации")
    def test_update_user_with_auth(self, auth_token):
        updated_data = {
            "email": "test_update_cred@example.com",
            "name": "UpdatedName",
            "password": "newpassword123"
        }
        
        with allure.step("Обновить данные пользователя с токеном авторизации"):
            response = UserMethods.update_user(
                auth_token, 
                updated_data['email'], 
                updated_data['name'], 
                updated_data['password']
            )
        
        with allure.step("Проверить успешное обновление"):
            assert response.status_code == 200
            assert response.json()['user']['email'] == updated_data['email']
            assert response.json()['user']['name'] == updated_data['name']

    @allure.title("Обновление пользователя без авторизации")
    @allure.description("Тест обновления данных пользователя без токена авторизации")
    def test_update_user_without_auth(self):
        updated_data = {
            "email": "test_update_cred@example.com",
            "name": "UpdatedName"
        }
        
        with allure.step("Попытаться обновить пользователя без токена авторизации"):
            response = UserMethods.update_user(
                None, 
                updated_data['email'], 
                updated_data['name']
            )
        
        with allure.step("Проверить ошибку 401 для неавторизованного доступа"):
            assert response.status_code == 401
            assert response.json()['message'] == ErrorMessages.UNAUTHORIZED