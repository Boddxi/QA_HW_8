"""
Протестируйте классы из модуля homework/models.py
"""
import pytest

from homework.models import Product
from homework.models import Cart


@pytest.fixture
def product():
    return [Product("book", 100, "This is a book", 1000),
            Product('journal', 50, 'This is a jornal', 500)]



class TestProducts:
    """
    Тестовый класс - это способ группировки ваших тестов по какой-то тематике
    Например, текущий класс группирует тесты на класс Product
    """

    def test_product_check_quantity_when_the_product_is_anough (self, product):
        # TODO напишите проверки на метод check_quantity
        assert product[0].check_quantity(2) == True


    def test_product_check_quantity_when_the_product_is_not_anough (self, product):
        assert product[0].check_quantity(2000) == False


    def test_product_buy(self, product):
        # TODO напишите проверки на метод buy
        product[1].buy(10)
        assert product[1].quantity == 490


    def test_product_buy_more_than_available(self, product):
        # TODO напишите проверки на метод buy,
        #  которые ожидают ошибку ValueError при попытке купить больше, чем есть в наличии
        with pytest.raises(ValueError) as assert_info:
            product[1].buy(1500)
        assert "Недостаточно продуктов" in str(assert_info.value)



class TestCart:
    """
    TODO Напишите тесты на методы класса Cart
        На каждый метод у вас должен получиться отдельный тест
        На некоторые методы у вас может быть несколько тестов.
        Например, негативные тесты, ожидающие ошибку (используйте pytest.raises, чтобы проверить это)
    """

    @pytest.fixture
    def cart(self):
        return Cart()


    def test_quantity_of_added_product_in_cart(self, product, cart):
        cart.add_product(product[0], 5)
        assert cart.products[product[0]] == 5


    def test_checking_that_the_product_is_in_cart(self, product, cart):
        cart.add_product(product[1], 20)
        assert product[1] in cart.products


    def test_remove_checking_count_of_the_remaining_product(self, product, cart):
        cart.add_product(product[0], 5)
        cart.remove_product(product[0],4)
        assert cart.products[product[0]] == 1


    def test_checking_the_removal_of_all_products(self, product, cart):
        cart.add_product(product[1], 10)
        cart.remove_product(product[1], 20 )
        assert product[1] not in cart.products


    def test_check_the_cart_is_empty_after_cleaning(self, product, cart):
        cart.add_product(product[1], 10)
        cart.clear()
        assert len(cart.products) == 0


    def test_get_total_price_if_cart_is_not_empty(self, product, cart):
        cart.add_product(product[0],30)
        cart.add_product(product[1], 50)
        total_price = cart.get_total_price()
        expected_price = (30*100)+(50*50)
        assert total_price == expected_price


    def test_get_total_price_if_cart_is_empty(self, product, cart):
        total_price = cart.get_total_price()
        assert total_price == 0


    def test_checking_buy_if_product_enouth(self, product, cart):
        cart.add_product(product[1], 6000)
        with pytest.raises(ValueError) as assert_info:
            cart.buy()
        assert "Недостаточно товара на складе" in str(assert_info.value)


    def test_checking_buy_if_product_is_not_enouth(self, product, cart ):
        cart.add_product(product[1], 10)
        cart.buy()
        assert product[1].quantity == 490








