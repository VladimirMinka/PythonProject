import pytest


def discount(n, m, currency):
    return f"{n * ((100 - m) / 100)} {currency}"


class Cart:
    def __init__(self):
        self._items = []

    def add_item(self, price):
        if price <= 0:
            raise ValueError("Цена должна быть положительной")
        self._items.append(price)

    def total(self):
        return sum(self._items)

    def apply_discount(self, percent):
        if not 0 <= percent <= 100:
            raise ValueError("Скидка от 0 до 100")
        return self.total() * (100 - percent) / 100

    def count(self):
        return len(self._items)


@pytest.mark.parametrize("currency", ["RUB", "USD"])
@pytest.mark.parametrize("price, percent, expected", [
    (100, 10, 90.0),
    (100, 100, 0.0),
    (100, 0, 100.0)
], ids=["discount 10%", "discount 100%", "without discount"])
def test_discount(price, percent, expected, currency):
    assert discount(price, percent, currency) == f"{expected} {currency}"


@pytest.fixture
def cart(request):
    c = Cart()
    for price in request.param:
        c.add_item(price)
    return c

#add_item — валидные значения. Параметризованный тест: добавь несколько цен подряд и проверь total() и count().

@pytest.mark.parametrize("cart,total, count", [
    ([10, 30, 20], 60, 3),
    ([20], 20, 1),
    ([], 0, 0)
], indirect=["cart"], ids=["3 товара", "1 товар", "пустая корзина"])
def test_add_item_valid(cart, total, count):
    assert cart.total() == total
    assert cart.count() == count

#add_item — невалидные значения. Параметризуй 0, -1, -999 и проверь, что метод бросает ValueError (pytest.raises).
@pytest.mark.parametrize("invalid_price", [0, -1, -999],
                         ids=["ноль", "минус 1", "минус 999"])
def test_add_item_invalid_price(invalid_price):
    c = Cart()
    with pytest.raises(ValueError, match="Цена должна быть положительной"):
        c.add_item(invalid_price)

#apply_discount — валидные проценты. Минимум 4 кейса, включая границы 0 и 100.
@pytest.mark.parametrize("cart, percent, expected", [
    ([100], 0, 100.0),
    ([100], 100, 0.0),
    ([100], 50, 50.),
    ([100], 10, 90.0)
], indirect=["cart"], ids=["скидка 0%", "скидка 100%", "скидка 50%", "скидка 10%"])
def test_apply_discount(cart, percent, expected):
    assert cart.apply_discount(percent) == pytest.approx(expected)


# apply_discount — невалидные проценты. Параметризуй -1, 101, 1000 и проверь ValueError.

@pytest.mark.parametrize("invalid_percent", [-1, 101, 1000],
                         ids=["минус 1%", "101%", "1000%"])
def test_apply_discount_invalid_percent(invalid_percent):
    c = Cart()
    c.add_item(100)
    with pytest.raises(ValueError, match="Скидка от 0 до 100"):
        c.apply_discount(invalid_percent)
