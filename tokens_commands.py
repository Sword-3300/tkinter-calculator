from enum import Enum, auto

class Token(Enum):
    ADD = auto()
    SUBTRACT = auto()
    MULTIPLY = auto()
    DIVIDE = auto()

    PI = auto()
    E = auto()

    CLOSED_BRACKET = auto()
    OPENED_BRACKET = auto()

    SIN = auto()
    COS = auto()
    TAN = auto()
    ASIN = auto()
    ACOS = auto()
    ATAN = auto()

    POWER = auto()
    ROOT = auto()
    LOG = auto()
    RECIPROCAL = auto()

    DECIMAL = auto()
    NEGATIVE = auto()

class Command(Enum):
    CLEAR = auto()
    DELETE = auto()
    EQUALS = auto()

    TRIG_MENU = auto()
    EXP_MENU = auto()