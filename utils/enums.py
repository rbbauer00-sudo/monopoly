from enum import Enum, auto


class AppState(Enum):
    GAME = "game screen"
    TITLE = "title menu"
    SPLASH = "splash screen"
    POPUP = "popup menu"


class Operation(Enum):
    REPLACE = "replace"
    PUSH = "push"
    POP = "pop"
    QUIT = "quit"
