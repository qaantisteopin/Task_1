import pytest
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.database import Database
from praktikum.burger import Burger
from unittest.mock import Mock, patch

@pytest.fixture(scope="function")
def bun():
    mock_bun = Mock()
    mock_bun.name = "QA Легенда"
    mock_bun.price = 14.88
    mock_bun.get_name.return_value = "QA Легенда"
    mock_bun.get_price.return_value = 14.88
    return mock_bun

@pytest.fixture(scope="function")
def ingredient():
    mock_ingredient = Mock()
    mock_ingredient.type = "hot_sauce"
    mock_ingredient.name = "kcid"
    mock_ingredient.price = 14.88
    mock_ingredient.get_type.return_value = "hot_sauce"
    mock_ingredient.get_name.return_value = "kcid"
    mock_ingredient.get_price.return_value = 14.88
    return mock_ingredient

@pytest.fixture(scope="function")
def database_init():
    return Database()

@pytest.fixture(scope="function")
def burger_full(bun, ingredient):
    burger = Burger()
    burger.set_buns(bun)
    burger.add_ingredient(ingredient)
    return burger