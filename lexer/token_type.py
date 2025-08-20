from enum import Enum, auto


class TokenType(Enum):
    # one char no conflict
    LBRACK = auto()
    RBRACK = auto()
    LCURLBRACK = auto()
    RCURLBRACK = auto()
    COMMA = auto()
    DOT = auto()
    SEMICOLON = auto()
    COLON = auto()
    PLUS = auto()
    MINUS = auto()
    MUL = auto()
    DIV = auto()
    MOD = auto()
    VALUE = auto()
    CONCAT = auto()
    MATCHHOLDER = auto()

    # one char conflict
    ASSIGN = auto()
    LESS = auto()
    MORE = auto()
    NEG = auto()

    # two or three chars
    EQUAL = auto()
    NOTEQUAL = auto()
    LESSEQUAL = auto()
    MOREEQUAL = auto()
    OR = auto()
    AND = auto()
    XOR = auto()

    # keywords
    VAR = auto()
    CONST = auto()
    IF = auto()
    ELIF = auto()
    ELSE = auto()
    MATCH = auto()
    CASE = auto()
    DEFAULT = auto()
    WHILE = auto()
    FOR = auto()
    BREAK = auto()
    RETURN = auto()
    FUN = auto()

    # types
    INTEGER = auto()
    FLOAT = auto()
    STRING = auto()
    TRUE = auto()
    FALSE = auto()
    NULL = auto()

    IDENTIFIER = auto()
