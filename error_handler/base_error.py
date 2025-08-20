from lexer.position import Position


class BaseError(Exception):
    def __init__(self, *args: object, position: Position, buffer: str) -> None:
        super().__init__(*args)
        self._position = position
        self._buffer = buffer

    @property
    def position(self):
        return self._position

    @property
    def buffer(self):
        return self._buffer

    def __str__(self):
        return f"\n{self.__class__.__name__}\nNear {str(self._position)}:\n{self._buffer}\n{' '*(len(self._buffer)-1)}^"
