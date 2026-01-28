import pytest
from praktikum.bun import Bun

@pytest.fixture(scope="function")
def bun():
    bun = Bun()
    bun.name = "QA Легенда"
    bun.price = 14.88
    return bun