## 1. problem
```text
As a business owner
So that I can organise my ToyShops
I want to be able to create a new ToyShop

As a business owner
So that I can organise my ToyShops
I want my ToyShop to have a name and store toys

As a ToyShop manager
So that I can organise Toys stock
I want to be be able to create a Toy

As a ToyShop manager
So that I can organise Toys stock
I want a toy to have a name
```

## 2. class/function signature
```python
# Public attributes:
# - name, string eg. "Smyths Toys"
# - toys, list eg. [toy, toy2, toy3]
# Parameters:
# - name, string eg. "Smyths Toys"
class ToyShop:
    def __init_(self, name):
        self.name = name
        self.toys = []

    # Parameters:
    # - toy, Toy eg. toy = Toy()
    # Returns:
    # - None
    # Side effects:
    # - store the Toy in the self.toys
    # - if toy is not an instance of a Toy, raise TypeError()
    def add_toy(self, toy):
        pass

    # Parameters:
    # - None
    # Returns:
    # - list, eg. [toy1, toy2]
    # Side effects:
    # - None
    def view_toys(self):
        pass


# Public attribute:
# - name, string eg. "Ball"
# Parameters:
# - name, string eg. "Ball"
class Toy():
    def __init__(self, name):
        self.name = name

    # Parameters:
    # - None
    # Returns:
    # - string, eg. 'Nintendo'
    # Side effects:
    # - None
    def get_name(self):
        pass

```

## 3. examples
```python
# toyshop 
# scenario 1 - instantiates
toyshop = ToyShop('Smyths toys')

toyshop.name == 'Smyths toys'
toyshop.toys == []

# scenario 2 - adding a toy
toyshop = ToyShop('Smyths toys')
toy = Toy()
toyshop.add_toy(toy)

toyshop.toys == [toy]


# scenario 3 - seeing list of toys
toyshop = ToyShop('Smyths toys')
toy = Toy()
toy2 = Toy()

toyshop.add_toy(toy)
toyshop.add_toy(toy2)

toyshop.view_toys() == [toy, toy2]

# scenario 4 - raises TypeError if yoy not an instance of Toy
toyshop = ToyShop('Smyths toys')

with pytest.raises(TypeError) as error:
    toyshop.add_toy('ball')

str(error.value) == 'Can only add Toy instances to a ToyShop!'

# toy
# scenario 1 - instantiates
toy = Toy('Gameboy')

toy.name == 'Gameboy'

# scenario 2 - can tell its name
toy = Toy('Gameboy')

toy.get_name() == 'Gameboy'
```