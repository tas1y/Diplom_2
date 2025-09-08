import pytest
import allure
from faker import Faker
from methods.user_methods import UserMethods
from methods.order_methods import OrderMethods

fake = Faker()

@pytest.fixture
@allure.step("Генерация случайных данных пользователя")
def user_data():
    data = {
        "email": f"test_{fake.email()}",
        "password": fake.password(length=12),
        "name": fake.first_name()
    }
    return data

@pytest.fixture
def registered_user(user_data):
    response = UserMethods.register_user(
        user_data['email'],
        user_data['password'],
        user_data['name']
    )
    token = response.json()['accessToken']
    
    yield {**user_data, "token": token}
    
    UserMethods.delete_user(token)

@pytest.fixture
@allure.step("Получение токена зарегистрированного пользователя")
def auth_token(registered_user):
    return registered_user['token']

@pytest.fixture
@allure.step("Получение списка ID первых двух ингредиентов")
def ingredient_ids():
    ingredients_response = OrderMethods.get_ingredients()
    ingredients = ingredients_response.json()['data']
    return [ingredient['_id'] for ingredient in ingredients[:2]]

@pytest.fixture
def cleanup_user():
    user_data = {"token": None}
    yield user_data
    if user_data["token"]:
        UserMethods.delete_user(user_data["token"])