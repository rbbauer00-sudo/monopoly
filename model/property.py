from enum import Enum, auto
from dataclasses import dataclass, field
from collections.abc import Callable
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .game import GameData
    type LandingAction = Callable[[GameData, int], None]

__all__ = [
    "board_spaces",
    "BoardSpaceData",
    "property_states",
    "PropertyData",
    "PropertyGroup",
    "PropertyState",
    "StreetData",
    "StreetState",
]

# TODO: from game_functions import pay_income_tax, ...
def pay_income_tax(GameData, int) -> None:...
def pay_luxury_tax(GameData, int) -> None:...
def send_to_jail(GameData, int) -> None:...
def draw_chance(GameData, int) -> None:...
def draw_com_chest(GameData, int) -> None:...
def land_on_rr(GameData, int) -> None:...
def land_on_utility(GameData, int) -> None:...
def land_on_street(GameData, int) -> None:...


class PropertyGroup(Enum):
    PURPLE = "#4B0082"
    LIGHT_BLUE = "#87CEEB"
    MAGENTA = "#D9388E"
    ORANGE = "#F28500"
    RED = "#E$0C03"
    YELLOW = "#FFEB00"
    GREEN = "#00AE41"
    DARK_BLUE = "#0068B3"
    RAILROAD = "#00000000"
    UTILITY = "#00000000"


@dataclass(slots=True)
class PropertyState:
    property_id: int
    owner_id: int | None = None
    is_mortgaged: bool = False


@dataclass(slots=True)
class StreetState(PropertyState):
    buildings: int = 0


board_spaces: list[BoardSpaceData] = []
property_states: dict[int, PropertyState] = {}

# Basic Board Spaces
@dataclass(frozen=True, slots=True)
class BoardSpaceData:
    id: int
    name: str
    landing_action: LandingAction | None

space_ids = (
    0,  2,  4,  7,
    10, 17, 20, 22, 
    30, 33, 26, 28,
    40,
)

space_names = (
    "GO",            "Community Chest",  "Income Tax",    "Chance", 
    "Just Visiting", "Community Chest",  "Free Parking",  "Chance", 
    "Go to Jail",    "Community Chest",  "Chance",        "Luxury Tax",
    "In Jail",
)

space_actions = (
    None,            draw_com_chest,     pay_income_tax,  draw_chance,
    None,            draw_com_chest,     None,            draw_chance,
    send_to_jail,    draw_com_chest,     draw_chance,     pay_luxury_tax,
    None,
)

for id, name, action in zip(space_ids, space_names, space_actions):
    board_space = BoardSpaceData(
        id=id,
        name=name,
        landing_action=action
    )
    board_spaces.append(board_space)


# Railroads and Utilities
@dataclass(frozen=True, slots=True)
class PropertyData(BoardSpaceData):
    group: PropertyGroup

prop_ids = (5, 15, 25, 35, 12, 28)
prop_actions = (land_on_rr,) * 4 + (land_on_utility,) * 2
prop_groups = (PropertyGroup.RAILROAD,) * 4 + (PropertyGroup.UTILITY,) * 2
prop_names = (
    "Reading Railroad", "Pennsylvania RailRoad", 
    "B & O Railroad",   "Short Line", 
    "Electric Company", "Water Works",
)

for id, name, action, group in zip(prop_ids, prop_names, prop_actions, prop_groups):
    board_space = PropertyData(
        id=id,
        name=name,
        landing_action=action,
        group=group
    )
    board_spaces.append(board_space)
    property_state = PropertyState(id)
    property_states[id] = property_state


# Streets
@dataclass(frozen=True, slots=True)
class StreetData(PropertyData):
    price: int
    rents: tuple[int, int, int, int, int, int]
    
street_ids = (
    1,  3,
    6,  8,  9,
    11, 13, 14,
    16, 18, 19,
    21, 23, 34,
    26, 27, 29,
    31, 32, 34,
    37, 39,
)

street_names = (
    "Mediterranean Avenue",  "Baltic Avenue", 
    "Oriental Avenue",       "Vermont Avenue",         "Connecticut Avenue",
    "St. Charles Place",     "States Avenue",          "Virginia Avenue",
    "St. James Place",       "Tennessee Avenue",       "New York Avenue",
    "Kentucky Avenue",       "Indiana Avenue",         "Illinois Avenue",
    "Atlantic Avenue",       "Ventnor Avenue",         "Marvin Gardens",
    "Pacific Avenue",        "North Carolina Avenue",  "Pennsylvania Avenue",
    "Park Place",            "Boardwalk",
)

street_groups = (
    (PropertyGroup.PURPLE,) * 2 +
    (PropertyGroup.LIGHT_BLUE,) * 3 +
    (PropertyGroup.MAGENTA,) * 3 +
    (PropertyGroup.ORANGE,) * 3 +
    (PropertyGroup.RED,) * 3 +
    (PropertyGroup.YELLOW,) * 3 +
    (PropertyGroup.GREEN,) * 3 +
    (PropertyGroup.DARK_BLUE,) * 2
)

street_prices = (
    60,  60,
    100, 100, 120,
    140, 140, 160,
    180, 180, 200,
    220, 220, 240,
    260, 260, 280,
    300, 300, 320,
    350, 400,
)

street_rents = (
    (2,  10,  30,  90,   160,  250),  (4,  20,  60,  180,  320,  450),
    (6,  30,  90,  270,  400,  550),  (6,  30,  90,  270,  400,  550),  (8,  40, 100,  300,  450,  600),
    (10, 50,  150, 450,  625,  750),  (10, 50,  150, 450,  625,  750),  (12, 60, 180,  500,  700,  900),
    (14, 70,  200, 550,  750,  950),  (14, 70,  200, 550,  750,  950),  (16, 80, 220,  600,  800,  1000),
    (18, 90,  250, 700,  875,  1050), (18, 90,  250, 700,  875,  1050), (20, 100, 300, 750,  925,  1100),
    (22, 110, 330, 800,  975,  1150), (22, 110, 330, 800,  975,  1150), (24, 120, 360, 850,  1025, 1200),
    (26, 130, 390, 900,  1100, 1275), (26, 130, 390, 900,  1100, 1275), (28, 150, 450, 1000, 1200, 1400),
    (35, 175, 500, 1100, 1300, 1500), (50, 200, 600, 1400, 1700, 2000),

)

for id, name, group, price, rent in zip(
    street_ids, 
    street_names, 
    street_groups, 
    street_prices, 
    street_rents,
):
    board_space = StreetData(
        id=id,
        name=name,
        landing_action=land_on_street,
        group=group,
        price=price,
        rents=rent,
    )

    board_spaces.append(board_space)
    property_state = StreetState(id)
    property_states[id] = property_state

board_spaces = sorted(
    board_spaces, 
    key=lambda space: space.id,
)

