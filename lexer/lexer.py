from typing import Optional
from copy import copy
from sys import maxsize as MAX_INT
from typing import Tuple

from error_handler.base_error import BaseError
from .source import Source
from error_handler.error_handler import ErrorHandler
from .token import Token
from .position import Position
from .token_type import TokenType
from .token_type_dicts import (
    NO_CONFLICT_ONE_CHAR_OPERATORS,
    CONFLICT_ONE_CHAR_OPERATORS,
    TWO_CHAR_OPERATORS,
    KEYWORDS,
)
from .params import MAX_STRING_LEN, SPECIAL_CHARS_DICT, MAX_INT, MAX_EXP
from error_handler.lexer_errors import (
    NumberOverflowError,
    IntOverflowError,
    InvalidExponentError,
    ExponentOverflowError,
    StringOverflowError,
    StringEscapingError,
    UnexpectedEndOfFileError,
)


class Lexer:
    def __init__(self, source: Source, error_handler: ErrorHandler):
        self._source = source
        self._error_handler = error_handler
        self._character: str = ""
        self._next_char()

    def next_token(self) -> Optional[Token]:
        if not self._character:
            return
        if not self._skip_whitespace_or_comment():
            return
        if token := self._try_build_token():
            return token

    def _handle_error(self, critical: bool, error: BaseError):
        self._error_handler.on_lexer_error(
            critical,
            error,
        )

    def _try_build_token(self) -> Optional[Token]:
        if token := self._try_build_no_conflict_one_char_token():
            return token
        if token := self._try_build_number():
            return token
        if token := self._try_build_identifier_or_keyword():
            return token
        if token := self._try_build_string():
            return token
        if token := self._try_build_one_or_two_char_operator():
            return token

    def _skip_whitespace_or_comment(self) -> bool:
        while self._character and (self._character.isspace() or self._character == "$"):
            if self._character == "$":
                while self._character and self._character != "\n":
                    self._next_char()
            self._next_char()
        return False if not self._character else True

    def _try_build_no_conflict_one_char_token(self) -> Optional[Token]:
        if token_type := NO_CONFLICT_ONE_CHAR_OPERATORS.get(self._character):
            position = copy(self.position)
            self._next_char()
            return Token(token_type, position)

    def _try_build_one_or_two_char_operator(self) -> Optional[Token]:
        one_char_token_type = CONFLICT_ONE_CHAR_OPERATORS.get(self._character)
        position = copy(self.position)
        if token := self._build_two_char_operator(self._character, position):
            self._next_char()
            return token
        if one_char_token_type:
            return Token(one_char_token_type, position)

    def _build_two_char_operator(
        self, first_char: str, position: Position
    ) -> Optional[Token]:
        self._next_char()
        if self._character != "=":
            return
        if token_type := TWO_CHAR_OPERATORS.get(f"{first_char}{self._character}"):
            return Token(token_type, position)

    def _try_build_number(self) -> Optional[Token]:
        if not self._character.isdigit():
            return
        position = copy(self.position)
        if not (value := int(self._character)):
            self._next_char()
        if value > 0:
            value, _ = self._build_int_base(value)
        if self._character == ".":
            value = self._build_float_number(value)
        if self._character == "e" or self._character == "E":
            if exponent := self._build_exponent():
                value = value * 10**exponent
                if value > MAX_INT:
                    self._handle_error(
                        True,
                        NumberOverflowError(position=self.position, buffer=self.buffer),
                    )
                    return
        return Token(
            TokenType.INTEGER if type(value) == int else TokenType.FLOAT,
            position,
            value,
        )

    def _build_int_base(self, value) -> Tuple[int, int]:
        self._next_char()
        num_of_digits = 1
        while self._character and self._character.isdigit():
            digit = int(self._character)
            if not (MAX_INT - digit) / 10 - value > 0:
                self._handle_error(
                    True, IntOverflowError(position=self.position, buffer=self.buffer)
                )
            value = 10 * value + digit
            num_of_digits += 1
            self._next_char()
        return value, num_of_digits

    def _build_float_number(self, integer_part: int) -> float:
        self._next_char()
        if not self._character.isdigit():
            return float(integer_part)
        float_part, num_of_decimals = self._build_int_base(int(self._character))
        return integer_part + float_part / 10**num_of_decimals

    def _build_exponent(self) -> int:
        self._next_char()
        minus = False
        if self._character == "-":
            minus = True
            self._next_char()
        elif self._character == "+":
            minus = False
            self._next_char()
        if not self._character or not self._character.isdigit():
            self._handle_error(
                False, InvalidExponentError(position=self.position, buffer=self.buffer)
            )
            return 0
        exponent = int(self._character)
        exponent, _ = self._build_int_base(exponent)
        if exponent > MAX_EXP:
            self._handle_error(
                True, ExponentOverflowError(position=self.position, buffer=self.buffer)
            )
        return exponent if not minus else -exponent

    def _try_build_identifier_or_keyword(self) -> Optional[Token]:
        if not (self._character.isalpha() or self._character == "_"):
            return
        buffer = str(self._character)
        position = copy(self.position)
        self._next_char()
        while self._character and (self._character.isalnum() or self._character == "_"):
            buffer += self._character
            self._next_char()
            if len(buffer) > MAX_STRING_LEN:
                self._handle_error(
                    True,
                    StringOverflowError(position=self.position, buffer=self.buffer),
                )
                return
        if keyword_type := KEYWORDS.get(buffer):
            return Token(keyword_type, position)
        return Token(TokenType.IDENTIFIER, position, buffer)

    def _try_build_string(self) -> Optional[Token]:
        if self._character != '"':
            return
        buffer = ""
        position = copy(self.position)
        self._next_char()
        while self._character != '"':
            if self._character == "\\":
                self._next_char()
                if not self._character:
                    self._handle_error(
                        True,
                        UnexpectedEndOfFileError(
                            position=self.position, buffer=self.buffer
                        ),
                    )
                    return
                if not (escaped_char := SPECIAL_CHARS_DICT.get(self._character)):
                    self._handle_error(
                        False,
                        StringEscapingError(position=self.position, buffer=self.buffer),
                    )
                    escaped_char = "\\"
                self._character = escaped_char
            buffer += self._character
            self._next_char()
            if len(buffer) > MAX_STRING_LEN:
                self._handle_error(
                    True,
                    StringOverflowError(position=self.position, buffer=self.buffer),
                )
                return
            if not self._character:
                self._handle_error(
                    True,
                    UnexpectedEndOfFileError(
                        position=self.position, buffer=self.buffer
                    ),
                )
                return
        self._next_char()
        return Token(TokenType.STRING, position, buffer)

    def _next_char(self) -> None:
        self._source.next_char()
        self._character = self._source.current_char

    @property
    def position(self) -> Position:
        return self._source.position

    @property
    def buffer(self) -> str:
        return self._source.buffer
