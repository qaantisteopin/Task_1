import pytest
from praktikum.burger import Burger
from unittest.mock import Mock


class TestBurger:
    """Тесты для класса Burger"""

    
    def test_init(self):
        """Тест инициализации класса"""
        burger = Burger()
        assert burger.bun is None
        assert burger.ingredients == []

    def test_set_buns(self, bun):
        """Тестирование метода set_buns"""
        burger = Burger()
        burger.set_buns(bun)
        assert burger.bun == bun

    def test_set_buns_twice(self, bun):
        """Тестирование установки двух булочек"""
        burger = Burger()
        burger.set_buns(bun)  
        burger.set_buns(bun)  
        assert burger.bun == bun

    def test_add_ingredient_empy(self, bun, ingredient):
        """Тестирование метода add_ingredient"""
        burger = Burger()
        burger.set_buns(bun)
        burger.add_ingredient(ingredient)
        assert len(burger.ingredients) == 1
        assert burger.ingredients[0] == ingredient

    def test_add_ingredient_nonempty(self, burger_full, ingredient):
        """Тестирование добавления ингредиента в готовый бургер"""
        burger_full.add_ingredient(ingredient)
        assert len(burger_full.ingredients) == 2

    def test_remove_ingredient_valid(self, burger_full):
        """Тестирование метода remove_ingredient"""
        burger_full.remove_ingredient(0)
        assert len(burger_full.ingredients) == 0

    def test_remove_ingredient_indexerror(self, bun):
        """Тестирование метода remove_ingredient с пустым списком"""
        burger = Burger()
        burger.set_buns(bun)
        with pytest.raises(IndexError):
            burger.remove_ingredient(0)

    def test_remove_ingredient_outofrange(self, burger_full):
        """Тестирование метода remove_ingredient out of range"""
        with pytest.raises(IndexError):
            burger_full.remove_ingredient(99)

    
    def test_move_ingredient_same_pos(self, burger_full):
        """Тестирование метода move_ingredient не меняя позицию"""
        burger_full.move_ingredient(0, 0)
        assert len(burger_full.ingredients) == 1

    def test_move_ingredient_forward(self, burger_full):
        """Тестирование метода move_ingredient перемещение вперед"""
        mock_ingredient = Mock()
        mock_ingredient.type = "meat"
        mock_ingredient.name = "beef"
        mock_ingredient.price = 1.50
        burger_full.add_ingredient(mock_ingredient)
        burger_full.move_ingredient(0, 1)
        assert burger_full.ingredients[1].get_name() == "kcid"

    def test_move_ingredient_backward(self, burger_full):
        """Тестирование метода move_ingredient перемещение назад"""
        mock_ingredient = Mock()
        mock_ingredient.type = "meat"
        mock_ingredient.name = "beef"
        mock_ingredient.price = 1.50
        mock_ingredient.get_type.return_value = "meat"
        mock_ingredient.get_name.return_value = "beef"
        mock_ingredient.get_price.return_value = 1.50
        burger_full.add_ingredient(mock_ingredient)
        burger_full.move_ingredient(1, 0)  # 1→0
        assert burger_full.ingredients[0].get_name() == "beef"

    def test_move_empty_list(self, bun):
        """Тестирование метода move_ingredient с пустым списком"""
        burger = Burger()
        burger.set_buns(bun)
        with pytest.raises(IndexError):
            burger.move_ingredient(0, 0)

    def test_move_invalid_source(self, burger_full):
        """Тестирование метода move_ingredient с несуществующим индексом источника"""
        with pytest.raises(IndexError):
            burger_full.move_ingredient(99, 0)

    def test_get_price_only_bun(self, bun):
        """Тестирование метода get_price только за булочку"""
        burger = Burger()
        burger.set_buns(bun)
        assert burger.get_price() == 29.76

    def test_get_price_zero_price(self):
        """Тестирование метода get_price c 0 ценой"""
        burger = Burger()
        mock_bun = Mock()
        mock_bun.name = "Free"
        mock_bun.price = 0.0
        mock_ingredient = Mock()
        mock_ingredient.type = "sauce"
        mock_ingredient.name = "free"
        mock_ingredient.price = 0.0
        mock_bun.get_name.return_value = "Free" 
        mock_bun.get_price.return_value = 0.0 
        mock_ingredient.get_type.return_value = "sauce"
        mock_ingredient.get_name.return_value = "free"
        mock_ingredient.get_price.return_value = 0.0
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_ingredient)
        assert burger.get_price() == 0.0

    def test_get_price_full(self, burger_full):
        """Тестирование метода get_price за полноценный бургер"""
        assert pytest.approx(burger_full.get_price()) == 44.64

    def test_get_price_no_bun(self):
        """Тестирование метода get_price с бургером без булочек"""
        burger = Burger()
        mock_ingredient = Mock()
        mock_ingredient.type = "sauce"
        mock_ingredient.name = "s"
        mock_ingredient.price = 10.0
        burger.add_ingredient(mock_ingredient)
        with pytest.raises(AttributeError):
            burger.get_price()

    
    def test_get_receipt_full(self, burger_full):
        """Тестирование метода get_receipt"""
        expected = """(==== QA Легенда ====)
= hot_sauce kcid =
(==== QA Легенда ====)

Price: 44.64"""
        assert burger_full.get_receipt() == expected

    def test_get_receipt_no_ingredients(self):
        """Тестирование метода get_receipt без ингредиентов"""
        burger = Burger()
        mock_bun = Mock()
        mock_bun.name = "Solo Bun"
        mock_bun.price = 50.0
        mock_bun.get_name.return_value = "Solo Bun" 
        mock_bun.get_price.return_value = 50.0
        burger.set_buns(mock_bun)
        expected = """(==== Solo Bun ====)
(==== Solo Bun ====)

Price: 100.0"""
        assert burger.get_receipt() == expected

    def test_get_receipt_no_bun(self):
        """Тестирование метода get_receipt без булочек"""
        burger = Burger()
        mock_ingredient = Mock()
        mock_ingredient.type = "sauce"
        mock_ingredient.name = "s"
        mock_ingredient.price = 10.0
        burger.add_ingredient(mock_ingredient)
        with pytest.raises(AttributeError):
            burger.get_receipt()
