import pytest
from praktikum.ingredient import Ingredient

class TestIngredient:
    """Тесты для класса Bun."""

    @pytest.mark.parametrize("ingredient_type, name, price", [
        ("соус","секретный ингредиент", 0.0),
        ("sause","секретный ингредиент", 10.78),
        ("котлета", "хумус", 150.78)
    ])
    def test_ingredient_parametrize_valid(self, ingredient_type, name, price):
        """Параметризованные тесты инициализации."""
        ingredient = Ingredient(ingredient_type, name, price)
        assert ingredient.type == ingredient_type
        assert ingredient.name == name
        assert ingredient.price == price

    def test_get_ingredient_type_ingredient_valid(self):
        """Проверка метода get_type"""
        ingredient = Ingredient("hot_sauce","The Last Kiss", 14.88)
        assert ingredient.get_type() == ingredient.type

    def test_get_name_ingredient_valid(self):
        """Проверка метода get_name"""
        ingredient = Ingredient("hot_sauce","The Last Kiss", 14.88)
        assert ingredient.get_name() == ingredient.name

    def test_get_price_ingredient_valid(self):
        """Проверка метода get_price"""
        ingredient = Ingredient("hot_sauce","The Last Kiss", 14.88)
        assert pytest.approx(ingredient.get_price()) == ingredient.price 