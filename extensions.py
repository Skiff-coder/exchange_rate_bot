import requests
import json
from config import keys


class APIException(Exception):
    pass


class Converter:
    @staticmethod
    def get_price(quote: str, base: str, amount: str):


        if quote == base:
            raise APIException(f'Нельзя конвертировать одинаковые валюты: {quote}')
        try:
            quote_ticker = keys[quote.lower()]
        except KeyError:
            raise APIException(f'Не удалось обработать валюту "{quote}"')
        try:
            base_ticker = keys[base.lower()]
        except KeyError:
            raise APIException(f'Не удалось обработать валюту "{base}"')
        try:
            amount = float(amount.replace(',', '.'))
            if amount <= 0:
                raise APIException('Количество валюты должно быть больше 0')
        except ValueError:
            raise APIException(f'Неверное количество валюты: "{amount}"')
        try:
            url = f'https://api.exchangerate-api.com/v4/latest/{quote_ticker}'
            response = requests.get(url)
            data = response.json()

            if 'rates' not in data:
                raise APIException('Ошибка при получении курса валют')

            rate = data['rates'][base_ticker]
            total = amount * rate

            return round(total, 2)
        except Exception as e:
            raise APIException(f'Ошибка при конвертации: {str(e)}')
