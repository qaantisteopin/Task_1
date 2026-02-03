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
    return mock_bun

@pytest.fixture(scope="function")
def ingredient():
    mock_ingredient = Mock()
    mock_ingredient.type = "hot_sauce"
    mock_ingredient.name = "kcid"
    mock_ingredient.price = 14.88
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