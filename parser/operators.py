from enum import Enum, auto

from lexer.token_type import TokenType


class EqualityOperator(Enum):
    EQUAL = auto()
    NOTEQUAL = auto()


class ComparisonOperator(Enum):
    LESS = auto()
    LESSEQUAL = auto()
    MORE = auto()
    MOREEQUAL = auto()


class AdditionOperator(Enum):
    PLUS = auto()
    MINUS = auto()


class MultiplicationOperator(Enum):
    MUL = auto()
    DIV = auto()
    MOD = auto()


MAP_TOKEN_TYPE_ON_OPERATOR = {
    TokenType.EQUAL: EqualityOperator.EQUAL,
    TokenType.NOTEQUAL: EqualityOperator.NOTEQUAL,
    TokenType.LESS: ComparisonOperator.LESS,
    TokenType.LESSEQUAL: ComparisonOperator.LESSEQUAL,
    TokenType.MORE: ComparisonOperator.MORE,
    TokenType.MOREEQUAL: ComparisonOperator.MOREEQUAL,
    TokenType.PLUS: AdditionOperator.PLUS,
    TokenType.MINUS: AdditionOperator.MINUS,
    TokenType.MUL: MultiplicationOperator.MUL,
    TokenType.DIV: MultiplicationOperator.DIV,
    TokenType.MOD: MultiplicationOperator.MOD,
}
