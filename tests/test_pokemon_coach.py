from lib.pokemon_coach import PokemonCoach
import pytest

# scenario 1
def test_pokemon_coach_instantiates():
    pokemon_coach = PokemonCoach('Ash')

    assert pokemon_coach.name == 'Ash'
    assert pokemon_coach.pokemon_cards == []

# scenario 2
def test_pokemon_coach_adds_new_pokemon():
    pokemon_coach = PokemonCoach('Ash')

    pokemon_coach.add_a_pokemon('Mewtwo')

    assert pokemon_coach.pokemon_cards == ['Mewtwo']

# scenario 3
def test_pokemon_coach_can_see_pokemons():
    pokemon_coach = PokemonCoach('Ash')

    pokemon_coach.add_a_pokemon('Bulbasaur')
    pokemon_coach.add_a_pokemon('Wartortle')

    assert pokemon_coach.see_pokemons() == ['Bulbasaur', 'Wartortle']

# scenario last - exception in add_a_pokemon()
def test_add_a_non_string_object_as_pokemon_raises_a_valueerror():
    pokemon_coach = PokemonCoach('Ash')
    with pytest.raises(ValueError) as error:
        pokemon_coach.add_a_pokemon(False)

    actual = str(error.value)

    expected = 'Pokemon can only be represented with a string!'

    assert actual == expected