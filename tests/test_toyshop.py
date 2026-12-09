from lib.toyshop import ToyShop
from lib.toy import Toy
import pytest

# toyshop 
# scenario 1 - instantiates
def test_toyshop_instantiates():
    toyshop = ToyShop('Smyths toys')

    assert toyshop.name == 'Smyths toys'
    assert toyshop.toys == []

# scenario 2 - adding a toy #TODO - continue from here
def test_toyshop_add_toy():
    toyshop = ToyShop('Smyths toys')
    toy = Toy('ball')
    toyshop.add_toy(toy)

    assert toyshop.toys == [toy]

# scenario 3 - seeing list of toys
def test_toyshop_can_see_list_of_toys():
    toyshop = ToyShop('Smyths toys')
    toy = Toy('ball')
    toy2 = Toy('barbie')

    toyshop.add_toy(toy)
    toyshop.add_toy(toy2)

    toyshop.view_toys() == [toy, toy2]

# scenario 4 - raises TypeError if yoy not an instance of Toy
def test_toyshop_raises_type_error_if_toy_not_toy_type():
    toyshop = ToyShop('Smyths toys')

    with pytest.raises(TypeError) as error:
        toyshop.add_toy('ball')

    assert str(error.value) == 'Can only add Toy instances to a ToyShop!'