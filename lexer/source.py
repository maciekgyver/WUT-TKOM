from .position import Position
from error_handler.lexer_errors import DifferentNewlineError
from .params import SOURCE_BUFFER_LEN


class Source:
    def __init__(self, stream):
        self._current_position = Position()
        self._previous_position = Position()
        self._current_char = None
        self._previously_read_char = None
        self._stream = stream
        self._newline = None
        self._buffer = str()

    @property
    def current_char(self) -> str:
        return self._current_char

    @property
    def position(self) -> Position:
        return (
            self._current_position
            if self._current_char != "\n"
            else self._previous_position
        )

    @property
    def buffer(self) -> str:
        return self._buffer

    def next_char(self) -> None:
        char = (
            self._previously_read_char
            if self._previously_read_char
            else self._stream.read(1)
        )
        self._current_position.next_char()
        self._change_buffer(char)
        self._previously_read_char = None
        if not char:
            self._current_char = None
            return
        if not self._newline:
            self._newline = self._try_build_newline(
                char, "\n", "\r"
            ) or self._try_build_newline(char, "\r", "\n")
            if self._newline:
                self._set_params_for_newline()
                return
        if self._check_for_newline(char):
            self._set_params_for_newline()
            return
        self._current_char = char

    def _try_build_newline(
        self, char: str, first_char_to_check: str, sec_char_to_check: str
    ) -> str:
        if char == first_char_to_check:
            next_char = self._stream.read(1)
            self._current_position.next_char()
            if next_char == sec_char_to_check:
                self._change_buffer(next_char)
                return f"{first_char_to_check}{sec_char_to_check}"
            self._previously_read_char = next_char
            return first_char_to_check

    def _check_for_newline(self, char: str) -> bool:
        if not self._newline:
            return False
        if len(self._newline) == 1 and char == self._newline:
            return True
        if self._newline[0] == char:
            next_char = self._stream.read(1)
            if self._newline[1] == next_char:
                self._change_buffer(next_char)
                return True
            raise DifferentNewlineError

    def _set_params_for_newline(self) -> None:
        self._previous_position.set_position(self._current_position)
        self._current_position.next_line()
        self._current_char = "\n"

    def _change_buffer(self, char) -> None:
        if len(self._buffer) < SOURCE_BUFFER_LEN:
            self._buffer += char
            return
        self._buffer = self._buffer[1:] + char
