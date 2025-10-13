import faker
import requests

from src.config import Config


# Класс для ингредиентов, используется для генерации рецептов бургеров в тестах
class Ingredients:
    _buns_ = []
    _sauces_ = []
    _fillings_ = []

    def load_ingredients(self):
        response = requests.get(Config.API_INGREDIENTS)
        ingredients = response.json()
        if not ingredients.get("success"):
            raise ValueError("API вернул неуспешный ответ на запрос ингредиентов")

        self._buns_ = []
        self._sauces_ = []
        self._fillings_ = []

        for item in ingredients["data"]:
            ingredient_type = item.get("type")
            if ingredient_type == "bun":
                self._buns_.append(item)
            elif ingredient_type == "sauce":
                self._sauces_.append(item)
            elif ingredient_type == "main":
                self._fillings_.append(item)

    def get_buns(self):
        return self._buns_

    def get_buns_number(self):
        return len(self._buns_)

    def get_sauces(self):
        return self._sauces_

    def get_sauces_number(self):
        return len(self._sauces_)

    def get_fillings(self):
        return self._fillings_

    def get_fillings_number(self):
        return len(self._fillings_)

# В Firefox иногда не отрабатывалось клики по значку показа пароля и в некоторых других случаях, хотя в Chrome всё работало
# Помогло решение с использованием скрипта
def click_on_element_by_script(driver, element):
    driver.execute_script("arguments[0].click();", element)

# В Firefox при использовании ActionChains метод drag_and_drop не работает, хотя в Chrome всё работает
# Помогло решение с эмуляцией HTML5 drag-and-drop
def drag_and_drop_by_script(driver, source, target):
    driver.execute_script("""
        const source = arguments[0];
        const target = arguments[1];
        const dataTransfer = new DataTransfer();

        source.dispatchEvent(new DragEvent('dragstart', { 
            bubbles: true, 
            cancelable: true, 
            dataTransfer: dataTransfer 
        }));

        target.dispatchEvent(new DragEvent('dragover', { 
            bubbles: true, 
            cancelable: true, 
            dataTransfer: dataTransfer 
        }));

        target.dispatchEvent(new DragEvent('drop', { 
            bubbles: true, 
            cancelable: true, 
            dataTransfer: dataTransfer 
        }));

        source.dispatchEvent(new DragEvent('dragend', { 
            bubbles: true, 
            cancelable: true, 
            dataTransfer: dataTransfer 
        }));
    """, source, target)

# Генератор email
def get_email():
    fake = faker.Faker('ru_RU')
    email = fake.email()
    return email

# Генератор данных для регистрации
def get_signup_data():
    fake = faker.Faker('ru_RU')
    email = '0'+fake.email()
    password = fake.password()
    name = fake.first_name()
    return email, password, name
