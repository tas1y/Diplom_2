import allure
from methods.user_methods import UserMethods
from data import ErrorMessages
from faker import Faker

fake = Faker()

@allure.feature("Регистрация пользователя")
class TestRegisterUser:
    @allure.title("Регистрация уникального пользователя")
    @allure.description("Тест успешной регистрации уникального пользователя")
    def test_register_unique_user(self, registered_user):
        with allure.step("Проверить что данные пользователя успешно созданы"):
            assert registered_user['email'] is not None
            assert registered_user['token'] is not None

    @allure.title("Регистрация существующего пользователя")
    @allure.description("Тест попытки регистрации с учетными данными существующего пользователя")
    def test_register_existing_user(self, registered_user):
        with allure.step("Попытаться зарегистрировать существующего пользователя"):
            response = UserMethods.register_user(
                registered_user['email'], 
                registered_user['password'], 
                registered_user['name']
            )
        
        with allure.step("Проверить ошибку 403 для существующего пользователя"):
            assert response.status_code == 403
            assert response.json()['message'] == ErrorMessages.USER_EXISTS

    @allure.title("Регистрация без пароля")
    @allure.description("Тест регистрации с отсутствующим полем пароля")
    def test_register_missing_password_field(self):
        with allure.step("Зарегистрировать пользователя без пароля"):
            response = UserMethods.register_user(fake.email(), "", "TestUser")
        
        with allure.step("Проверить ошибку 403 для отсутствующего поля"):
            assert response.status_code == 403
            assert 'required field' in response.json()['message'].lower()

    @allure.title("Регистрация без email")
    @allure.description("Тест регистрации с отсутствующим полем email")
    def test_register_missing_email_field(self):
        with allure.step("Зарегистрировать пользователя без email"):
            response = UserMethods.register_user("", "password123", "TestUser")
        
        with allure.step("Проверить ошибку 403 для отсутствующего поля"):
            assert response.status_code == 403
            assert 'required field' in response.json()['message'].lower()