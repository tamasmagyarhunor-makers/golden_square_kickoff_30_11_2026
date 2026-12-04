class PokemonCoach():
    def __init__(self, name):
        self.name = name
        self.pokemon_cards = []

    def add_a_pokemon(self, pokemon):
        if isinstance(pokemon, str):
            self.pokemon_cards.append(pokemon)
        else:
            raise ValueError('Pokemon can only be represented with a string!')
    
    def see_pokemons(self):
        return self.pokemon_cards