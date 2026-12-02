from utils import *

from models import AppData, Transition
from states import splash, title, game, popup

logger = logging.getLogger(__name__)


STATES = {
    AppState.SPLASH: splash,
    AppState.TITLE: title,
    AppState.GAME: game,
    AppState.POPUP: popup,
}


def current_state(app: AppData) -> AppState:
    return app.state_stack[-1]


def apply_transition(
        app: AppData,
        transition: Transition | None,
) -> None:

    if transition is None:
        return

    operation = transition.operation
    target = transition.target

    match operation:

        case Operation.REPLACE | Operation.PUSH:

            if target is None:
                raise ValueError("Target state cannot be 'None'")

            if operation is Operation.REPLACE:
                old_state = current_state(app)
                STATES[old_state].exit(app)
                app.state_stack.pop()

            app.state_stack.append(target)
            STATES[target].enter(app)

        case Operation.POP:

            if len(app.state_stack) <= 1:
                raise RuntimeError(
                    "Cannot po the base application state"
                )

            old_state = current_state(app)
            STATES[old_state].exit(app)
            app.state_stack.pop()

        case Operation.QUIT:
            app.running = False

    logger.debug(
        "%s: %s",
        operation.name,
        [state.name for state in app.state_stack]
    )


def handle_events(app: AppData) -> None:

    for event in pg.event.get():
        if event.type == pg.QUIT:
            app.running = False
            return

        state = STATES[current_state(app)]

        transition = state.handle_event(app, event)
        apply_transition(app, transition)

        if not app.running:
            return


def update(app: AppData, dt_ms: int) -> None:
    state = STATES[current_state(app)]

    transition = state.update(app, dt_ms)
    apply_transition(app, transition)


def draw(app: AppData) -> None:

    for state in app.state_stack:
        STATES[state].draw(app, app.screen)

    pg.display.flip()


def initialize() -> AppData:

    pg.init()

    screen = pg.display.set_mode((SCR_W, SCR_H))
    pg.display.set_caption("Monopoly")

    app = AppData(
        screen=screen,
        clock=pg.time.Clock(),
        font = DEFAULT_FONT,
    )

    STATES[current_state(app)].enter(app)

    return app


def run() -> None:

    try:
        app = initialize()

        while app.running:
            dt_ms: int = app.clock.tick(FPS)

            handle_events(app)

            if not app.running:
                break

            update(app, dt_ms)

            if not app.running:
                break

            draw (app)

        while app.state_stack:
            state = app.state_stack.pop()
            STATES[state].exit(app)

    except GameRuleViolation as e:
        logger.exception("GameRuleViolation: %s", e)

    except Exception as e:
        logger.exception("Unhandled application error: %s", e)
        raise

    finally:
        pg.quit()