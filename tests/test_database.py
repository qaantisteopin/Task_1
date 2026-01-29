import pytest
from praktikum.database import Database


class TestDatabase:
    """Тесты для класса Database"""

    def test_get_available_buns_valid(self, database_init):
        """Проверка метода get_available_buns"""
        assert database_init.available_buns() == database_init.buns

    def test_get_available_ingredients_valid(self, database_init):
        """Проверка метода get_available ingredients"""
        assert database_init.available_ingredients() == database_init.ingredients


