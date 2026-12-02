from utils import *

@dataclass
class AppData:
    clock: pg.Clock
    font: pg.Font
    screen: pg.Surface
    state_stack: list[AppState] = field(default_factory= list)
    running: bool = True


@dataclass
class Transition:
    target: AppState
    operation: Operation