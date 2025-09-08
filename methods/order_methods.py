import requests
import allure
from data import URLs

class OrderMethods:
    @staticmethod
    @allure.step("Создание заказа")
    def create_order(token=None, ingredients=None):
        headers = {}
        if token:
            headers['Authorization'] = token
        
        payload = {"ingredients": ingredients or []}
        return requests.post(URLs.ORDERS, headers=headers if headers else None, json=payload)

    @staticmethod
    @allure.step("Получение заказа")
    def get_orders(token=None):
        headers = {}
        if token:
            headers['Authorization'] = token
        
        return requests.get(URLs.ORDERS, headers=headers if headers else None)

    @staticmethod
    @allure.step("Получение списка ингридиентов")
    def get_ingredients():
        return requests.get(URLs.INGREDIENTS)