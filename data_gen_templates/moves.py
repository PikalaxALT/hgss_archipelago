# data_gen_templates/moves.py
#
# Copyright (C) 2026 James Petersen <m@jamespetersen.ca>
# Licensed under MIT. See LICENSE

from collections.abc import Mapping
from enum import IntEnum
from dataclasses import dataclass

from .species import PokemonType

class MoveCategory(IntEnum):
    DUMMY = 0 # TEMPLATE: DELETE
    # TEMPLATE: MOVE_CATEGORIES

@dataclass(frozen=True)
class Move:
    id: int
    type: PokemonType
    category: MoveCategory
    pp: int
    priority: int = 0
    accuracy: int = 100
    power: int = 0

moves: Mapping[str, Move] = {
    # TEMPLATE: MOVES
}
