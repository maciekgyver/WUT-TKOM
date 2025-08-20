from typing import Union
from .token_type import TokenType
from .position import Position


class Token:
    def __init__(
        self,
        token_type: TokenType,
        position: Position,
        value: Union[str, int, float, None] = None,
    ):
        self._token_type = token_type
        self._value = value
        self._position = position

    @property
    def token_type(self) -> TokenType:
        return self._token_type

    @property
    def position(self) -> Position:
        return self._position

    @property
    def value(self) -> Union[str, int, float, None]:
        return self._value
