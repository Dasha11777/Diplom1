import pytest 
from unittest.mock import Mock 
 
from praktikum.burger import Burger 
 
@pytest.fixture 
def burger(): 
    return Burger() 
 
@pytest.fixture 
def ingredient_factory(): 
    def _create(name, price, ingredient_type="SAUCE"): 
        mock = Mock() 
        mock.name = name 
        mock.price = price 
        mock.get_price = Mock(return_value=price)
        mock.get_name = Mock(return_value=name)
        mock.get_type = Mock(return_value=ingredient_type)
        return mock 
    return _create 

@pytest.fixture
def bun_factory():
    def _create(name, price):
        mock = Mock()
        mock.name = name
        mock.price = price
        mock.get_price = Mock(return_value=price)
        mock.get_name = Mock(return_value=name)
        return mock
    return _create
 
@pytest.mark.parametrize("ingredients, expected_names", [ 
    (["Tomato", "Lettuce"], ["Tomato", "Lettuce"]), 
    (["Cheese", "Cheese"], ["Cheese", "Cheese"]),  # оба добавляются
    ([], []), 
]) 
def test_add_ingredient_add_multiple_ingredients(burger, ingredient_factory, ingredients, expected_names): 
    for name in ingredients: 
        ing = ingredient_factory(name, 10) 
        burger.add_ingredient(ing) 
    actual_names = [i.name for i in burger.ingredients] 
    assert actual_names == expected_names 
 
def test_remove_ingredient_remove_existing_ingredient(burger, ingredient_factory): 
    ing1 = ingredient_factory("Tomato", 10) 
    ing2 = ingredient_factory("Lettuce", 5) 
    burger.add_ingredient(ing1) 
    burger.add_ingredient(ing2) 
    burger.remove_ingredient(0)  # удаляем по индексу
    names = [i.name for i in burger.ingredients] 
    assert names == ["Lettuce"] 
 
def test_remove_ingredient_remove_non_existing_ingredient_raises_error(burger): 
    # удаление по несуществующему индексу должно вызвать ошибку
    with pytest.raises(IndexError):
        burger.remove_ingredient(0)
 
def test_get_price_with_ingredients(burger, ingredient_factory, bun_factory): 
    bun = bun_factory("White bun", 100)
    burger.set_buns(bun)
    ing1 = ingredient_factory("Ketchup", 15) 
    ing2 = ingredient_factory("Cheese", 50) 
    burger.add_ingredient(ing1) 
    burger.add_ingredient(ing2) 
    assert burger.get_price() == 265  # 100*2 + 15 + 50
 
def test_get_price_only_bun(burger, bun_factory): 
    bun = bun_factory("White bun", 100)
    burger.set_buns(bun)
    assert burger.get_price() == 200  # 100*2

def test_set_buns(burger, bun_factory):
    bun = bun_factory("Sesame bun", 50)
    burger.set_buns(bun)
    assert burger.bun == bun

def test_move_ingredient(burger, ingredient_factory):
    ing1 = ingredient_factory("Tomato", 10)
    ing2 = ingredient_factory("Lettuce", 5)
    ing3 = ingredient_factory("Cheese", 20)
    burger.add_ingredient(ing1)
    burger.add_ingredient(ing2)
    burger.add_ingredient(ing3)
    
    burger.move_ingredient(0, 2)  # перемещаем первый на последнее место
    names = [i.name for i in burger.ingredients]
    assert names == ["Lettuce", "Cheese", "Tomato"]

def test_get_receipt(burger, ingredient_factory, bun_factory):
    bun = bun_factory("White bun", 100)
    burger.set_buns(bun)
    ing1 = ingredient_factory("Ketchup", 15, "SAUCE")
    ing2 = ingredient_factory("Cheese", 50, "FILLING")
    burger.add_ingredient(ing1)
    burger.add_ingredient(ing2)
    
    receipt = burger.get_receipt()
    assert "(==== White bun ====)" in receipt
    assert "= sauce Ketchup =" in receipt
    assert "= filling Cheese =" in receipt
    assert "Price: 265" in receipt