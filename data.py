class URLs:
    BASE = 'https://stellarburgers.nomoreparties.site/api'
    REGISTER = f'{BASE}/auth/register'
    LOGIN = f'{BASE}/auth/login'
    USER = f'{BASE}/auth/user'
    ORDERS = f'{BASE}/orders'
    INGREDIENTS = f'{BASE}/ingredients'

class ErrorMessages:
    USER_EXISTS = 'User already exists'
    UNAUTHORIZED = 'You should be authorised'
    INVALID_CREDENTIALS = 'email or password are incorrect'
    MISSING_INGREDIENTS = 'Ingredient ids must be provided'
    INVALID_HASH_INGREDIENTS = 'One or more ids provided are incorrect'