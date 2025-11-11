"""
Протестируйте классы из модуля homework/models.py
"""
import pytest

from homework.models import Product
from homework.models import Cart


@pytest.fixture
def book():
    return Product("book", 100, "This is a book", 1000)


@pytest.fixture
def journal():
    return Product('journal', 41, 'This is a journal', 500)


class TestProducts:
    """
    Тестовый класс - это способ группировки ваших тестов по какой-то тематике
    Например, текущий класс группирует тесты на класс Product
    """

    # Проверка граничных значений для достаточного количества
    def test_product_check_quantity_1000(self, book):
        assert book.check_quantity(book.quantity) == True  # ровно столько, сколько есть

    def test_product_check_quantity_999(self, book):
        assert book.check_quantity(book.quantity - 1) == True  # на 1 меньше

    def test_product_check_quantity_1(self, book):
        assert book.check_quantity(1) == True  # минимальное количество

    def test_product_check_quantity_0(self, book):
        assert book.check_quantity(0) == True  # нулевое количество

    # Проверка граничных значений для недостаточного количества
    def test_product_check_quantity_1001(self, book):
        assert book.check_quantity(book.quantity + 1) == False  # на 1 больше

    def test_product_check_quantity_9000(self, book):
        assert book.check_quantity(book.quantity * 2) == False  # значительно больше

    # Проверка успешной покупки
    def test_product_buy_success(self, journal):
        initial_quantity = journal.quantity
        journal.buy(23)
        assert journal.quantity == initial_quantity - 23

    # Проверка покупки всего доступного количества
    def test_product_buy_all_available(self, book):
        book.buy(book.quantity)
        assert book.quantity == 0

    # Проверка ошибки при покупке большего количества
    def test_product_buy_more_quantity(self, journal):
        with pytest.raises(ValueError) as assert_info:
            journal.buy(journal.quantity + 1)  # на 1 больше доступного
        assert "Недостаточно продукта" in str(assert_info.value)


class TestCart:
    """
    Тестовый класс для тестирования класса Cart
    """

    @pytest.fixture
    def cart(self):
        return Cart()

    # Проверка добавления продукта в корзину (всего количества)
    def test_add_product_to_cart(self, book, cart):
        cart.add_product(book, book.quantity)
        assert cart.products[book] == book.quantity

    # Проверка добавления одного продукта несколько раз
    def test_add_product_multiple_times(self, journal, cart):
        cart.add_product(journal, 5)
        cart.add_product(journal, 3)
        assert cart.products[journal] == 8

    # Проверка добавления нулевого количества продукта в корзину
    def test_add_zero_product_to_cart(self, book, cart):
        with pytest.raises(ValueError) as exc_info:
            cart.add_product(book, 0)
        assert f"Количество товара должно быть положительным числом" in str(exc_info.value)

    # Удаляем меньше чем добавили
    def test_remove_product_partial(self, book, cart):
        cart.add_product(book, 10)
        cart.remove_product(book, 3)
        assert cart.products[book] == 7

    # Удаляем ровно столько, сколько добавили
    def test_remove_product_exact(self, journal, cart):
        cart.add_product(journal, journal.quantity)
        cart.remove_product(journal, journal.quantity)
        assert journal not in cart.products

    # Удаляем больше чем добавили
    def test_remove_product_more_than_exists(self, book, cart):
        cart.add_product(book, 3)
        cart.remove_product(book, 5)
        assert book not in cart.products

    # Удаляем всю позицию без указания количества
    def test_remove_product_completely(self, book, cart):
        cart.add_product(book, 7)
        cart.remove_product(book)
        assert book not in cart.products

    # Проверяем удаление всего добавленного из корзины
    def test_clear_cart(self, book, journal, cart):
        cart.add_product(book, 2)
        cart.add_product(journal, 3)
        cart.clear()
        assert len(cart.products) == 0

    # Проверка точности расчета
    def test_get_total_price_precision(self, book, journal, cart):
        book_count = 2
        journal_count = 3

        cart.add_product(book, book_count)
        cart.add_product(journal, journal_count)

        total_price = cart.get_total_price()
        expected_price = book_count * 100 + journal_count * 41

        assert abs(total_price - expected_price) < 0.01

    # Проверка, что если в корзину не добавлен товар, то total_price равно 0
    def test_get_total_price_empty_cart(self, cart):
        assert cart.get_total_price() == 0

    # Успешная покупка нескольких товаров
    def test_buy_success(self, book, journal, cart):
        cart.add_product(book, 10)
        cart.add_product(journal, 5)
        cart.buy()
        assert len(cart.products) == 0

    # Покупаем весь доступный товар
    def test_buy_all_available_products(self, journal, cart):
        cart.add_product(journal, journal.quantity)
        cart.buy()
        assert journal.quantity == 0

    # Проверяем покупку, если не хватает количества одного товара
    def test_buy_more_quantity_single_product(self, journal, cart):
        cart.add_product(journal, 501)
        with pytest.raises(ValueError) as exc_info:
            cart.buy()
        assert "Недостаточно товара" in str(exc_info.value)

    #  Проверяем покупку, если в корзине два товара, но не хватает количества только одного товара
    def test_buy_more_quantity_different_products(self, book, journal, cart):
        initial_book_quantity = book.quantity
        initial_journal_quantity = journal.quantity
        cart.add_product(book, book.quantity)  # достаточно
        cart.add_product(journal, journal.quantity + 1)  # недостаточно
        with pytest.raises(ValueError):
            cart.buy()
        # Проверяем, что количество товаров не изменилось
        assert book.quantity == initial_book_quantity
        assert journal.quantity == initial_journal_quantity

    # Покупка, если корзина "пуста"
    def test_buy_empty_cart(self, cart):
        cart.buy()
        assert len(cart.products) == 0
