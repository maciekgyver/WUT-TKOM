class Position:
    def __init__(self, start_line: int = 1, start_col: int = 0):
        self._line = start_line
        self._col = start_col

    @property
    def line(self):
        return self._line

    @property
    def col(self):
        return self._col

    def set_position(self, position):
        self._line = position.line
        self._col = position.col

    def next_char(self):
        self._col += 1

    def next_line(self):
        self._line += 1
        self._col = 0

    def __str__(self):
        return f"Ln: {self.line}, Col: {self.col}"
