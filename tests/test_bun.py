import pytest
from praktikum.bun import Bun 


class TestBun:
    """Тесты для класса Bun."""

    @pytest.mark.parametrize(
        "name, price",
        [
            ("Free Bun", 0.0),
            ("Cheap Bun", 10.99),
            ("Кирилл Булка", 150.75),
        ],
    )
    def test_bun_init_parametrized(self, name, price):
        """Параметризованные тесты инициализации."""
        bun = Bun(name, price)
        assert bun.name == name
        assert bun.price == price

    def test_get_name_bun_valid(self):
        """Проверка метода get_name()."""
        bun = Bun("Большая булка", 14.88)
        assert bun.get_name() == bun.name

    def test_get_price_valid(self):
        """Проверка метода get_price()."""
        bun = Bun("Большая булка", 14.88)
        assert pytest.approx(bun.get_price()) == bun.price
