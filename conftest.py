import pytest
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.database import Database

@pytest.fixture(scope="function")
def bun():
    return Bun("QA Легенда", 14.88)

@pytest.fixture(scope="function")
def ingredient():
    return Ingredient("hot_sauce", "kcid", 14.88)

@pytest.fixture(scope="function")
def database_init():
    return Database