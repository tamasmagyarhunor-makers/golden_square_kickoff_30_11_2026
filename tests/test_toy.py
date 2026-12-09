from lib.toy import Toy

# toy
# scenario 1 - instantiates
def test_toy_instantiates():
    toy = Toy('Gameboy')

    assert toy.name == 'Gameboy'

# scenario 2 - can tell its name
def test_toy_can_say_name():
    toy = Toy('Gameboy')

    assert toy.get_name() == 'Gameboy'