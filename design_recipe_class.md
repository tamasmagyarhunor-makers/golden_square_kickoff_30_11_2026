## 1. problem
```text
As a Pokemon coach
So that I can have some pokemons
I want to be able to store pokemons
```
## 2. class and functions signature
```python
# Parameters
#  - name, str eg. 'Ash'
# Attributes
#  - name
#  - pokemon_cards
class PokemonCoach:
    def __init__(self, name):
        self.name = name
        self.pokemon_cards = []
    
    # Parameters:
    # - pokemon, str eg. 'Squirtle'
    # Returns:
    # - None
    # Side effects:
    # - stores the pokemon pokemon_cards
    # - raise Exception if pokemon is not a string
    def add_a_pokemon(self, pokemon):
        pass

    # Parameters:
    # - None
    # Returns:
    # - pokemon_cards, list eg. ['squirtle', 'charmander']
    # Side effects:
    # - None
    def see_pokemons(self):
        pass
```

## 3. examples
```python
# scenario 1
pokemon_coach = PokemonCoach('Ash')

pokemon_coach.name => 'Ash'
pokemon_coach.pokemon_cards => []

# scenario 2
pokemon_coach = PokemonCoach('Ash')

pokemon_coach.add_a_pokemon('Mewtwo')

pokemon_coach.pokemon_cards => ['Mewtwo']

# scenario 3
pokemon_coach = PokemonCoach('Ash')

pokemon_coach.add_a_pokemon('Bulbasaur')
pokemon_coach.add_a_pokemon('Wartortle')

pokemon_coach.see_pokemons() => ['Bulbasaur', 'Wartortle']

# scenario last - exception in add_a_pokemon()
pokemon_coach = PokemonCoach('Ash')
with pytest.raises(ValueError) as error:
    pokemon_coach.add_a_pokemon(False)

actual = str(error.value)

expected = 'Pokemon can only be represented with a string!'

actual == expected
```