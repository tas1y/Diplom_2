import allure
from methods.user_methods import UserMethods
from data import ErrorMessages

@allure.feature("Авторизация пользователя")
class TestLoginUser:
    @allure.title("Вход существующего пользователя")
    @allure.description("Тест входа с действительными учетными данными существующего пользователя")
    def test_login_existing_user(self, registered_user):
        with allure.step("Войти с учетными данными зарегистрированного пользователя"):
            response = UserMethods.login_user(registered_user['email'], registered_user['password'])
        
        with allure.step("Проверить успешный вход"):
            assert response.status_code == 200
            assert response.json()['success'] == True

    @allure.title("Вход с верным email и неверным паролем")
    @allure.description("Тест входа с существующим email и неправильным паролем")
    def test_login_correct_email_wrong_password(self, registered_user):
        with allure.step("Войти с верным email и неверным паролем"):
            response = UserMethods.login_user(registered_user['email'], "wrongpassword")
        
        with allure.step("Проверить ошибку 401 для неверных учетных данных"):
            assert response.status_code == 401
            assert response.json()['message'] == ErrorMessages.INVALID_CREDENTIALS

    @allure.title("Вход с неверным email и верным паролем")
    @allure.description("Тест входа с несуществующим email но правильным паролем")
    def test_login_wrong_email_correct_password(self, registered_user):
        with allure.step("Войти с неверным email но верным паролем"):
            response = UserMethods.login_user("nonexistent@example.com", registered_user['password'])
        
        with allure.step("Проверить ошибку 401 для неверных учетных данных"):
            assert response.status_code == 401
            assert response.json()['message'] == ErrorMessages.INVALID_CREDENTIALS

    @allure.title("Вход с неверным email и неверным паролем")
    @allure.description("Тест входа с несуществующим email и неправильным паролем")
    def test_login_wrong_email_wrong_password(self):
        with allure.step("Войти с неверным email и неверным паролем"):
            response = UserMethods.login_user("nonexistent@example.com", "wrongpassword")
        
        with allure.step("Проверить ошибку 401 для неверных учетных данных"):
            assert response.status_code == 401
            assert response.json()['message'] == ErrorMessages.INVALID_CREDENTIALS