import requests
import allure
from data import URLs

class UserMethods:
    @staticmethod
    @allure.step("Регистрация пользователя")
    def register_user(email, password, name):
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        return requests.post(URLs.REGISTER, json=payload)

    @staticmethod
    @allure.step("Авторизация пользователя")
    def login_user(email, password):
        payload = {
            "email": email,
            "password": password
        }
        return requests.post(URLs.LOGIN, json=payload)

    @staticmethod
    @allure.step("Обновление данных пользователя")
    def update_user(token, email=None, name=None, password=None):
        headers = {'Authorization': token}
        payload = {}
        if email:
            payload['email'] = email
        if name:
            payload['name'] = name
        if password:
            payload['password'] = password
        
        return requests.patch(URLs.USER, headers=headers, json=payload)

    @staticmethod
    @allure.step("Удаление пользователя")
    def delete_user(token):
        headers = {'Authorization': token}
        return requests.delete(URLs.USER, headers=headers)