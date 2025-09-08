import allure
from methods.order_methods import OrderMethods
from data import ErrorMessages

@allure.feature("Заказы пользователя")
class TestGetUserOrders:
    @allure.title("Получение заказов с авторизацией")
    @allure.description("Тест получения заказов пользователя с действительным токеном авторизации")
    def test_get_orders_with_auth(self, auth_token):
        with allure.step("Получить заказы с токеном авторизации"):
            response = OrderMethods.get_orders(auth_token)
        
        with allure.step("Проверить успешный ответ"):
            assert response.status_code == 200
            assert response.json()['success'] == True

    @allure.title("Получение заказов без авторизации")
    @allure.description("Тест получения заказов пользователя без токена авторизации")
    def test_get_orders_without_auth(self):
        with allure.step("Получить заказы без токена авторизации"):
            response = OrderMethods.get_orders()
        
        with allure.step("Проверить ошибку 401 для неавторизованного доступа"):
            assert response.status_code == 401
            assert response.json()['message'] == ErrorMessages.UNAUTHORIZED