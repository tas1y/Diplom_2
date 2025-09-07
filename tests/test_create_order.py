import allure
from methods.order_methods import OrderMethods
from data import ErrorMessages

@allure.feature("Создание заказов")
class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией")
    @allure.description("Тест создания заказа с действительным токеном авторизации")
    def test_create_order_with_auth(self, auth_token, ingredient_ids):
        with allure.step("Создать заказ с токеном авторизации"):
            response = OrderMethods.create_order(auth_token, ingredient_ids)
        
        with allure.step("Проверить успешный ответ"):
            assert response.status_code == 200
            assert response.json()['success'] == True
            assert '_id' in response.json()['order']

    @allure.title("Создание заказа без авторизации")
    @allure.description("Тест создания заказа без токена авторизации")
    def test_create_order_without_auth(self, ingredient_ids):
        with allure.step("Создать заказ без токена авторизации"):
            response = OrderMethods.create_order(None, ingredient_ids)
        
        with allure.step("Проверить успешный ответ но без ID заказа"):
            assert response.status_code == 200
            assert response.json()['success'] == True
            assert '_id' not in response.json()['order']

    @allure.title("Создание заказа без ингредиентов")
    @allure.description("Тест создания заказа с пустым списком ингредиентов")
    def test_create_order_no_ingredients(self, auth_token):
        with allure.step("Создать заказ с пустым списком ингредиентов"):
            response = OrderMethods.create_order(auth_token, [])
        
        with allure.step("Проверить ошибку 400 для отсутствующих ингредиентов"):
            assert response.status_code == 400
            assert response.json()['message'] == ErrorMessages.MISSING_INGREDIENTS

    @allure.title("Создание заказа с неверным хешем ингредиента")
    @allure.description("Тест создания заказа с недействительным ID ингредиента")
    def test_create_order_invalid_hash(self, auth_token):
        with allure.step("Создать заказ с неверным хешем ингредиента"):
            response = OrderMethods.create_order(auth_token, ["61c0c5a71d1f82001bdaaa65"])
        
        with allure.step("Проверить ошибку 400 для неверного ингредиента"):
            assert response.status_code == 400
            assert response.json()['message'] == ErrorMessages.INVALID_HASH_INGREDIENTS