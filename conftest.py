import pytest
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.database import Database
from praktikum.burger import Burger

@pytest.fixture(scope="function")
def bun():
    return Bun("QA Легенда", 14.88)

@pytest.fixture(scope="function")
def ingredient():
    return Ingredient("hot_sauce", "kcid", 14.88)

@pytest.fixture(scope="function")
def database_init():
    return Database()

@pytest.fixture(scope="function")
def burger_full(bun, ingredient):
    burger = Burger()
    burger.set_buns(bun)
    burger.add_ingredient(ingredient)
    return burger