import pytest
from praktikum.bun import Bun

@pytest.fixture(scope="function")
def bun():
    return Bun("QA Легенда", 14.88)