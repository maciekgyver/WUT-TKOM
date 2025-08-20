from .base_error import BaseError


class ErrorHandler:
    def __init__(self):
        self._lexer_errors = []
        self._parser_errors = []

    def on_lexer_error(self, critical: bool, error: BaseError):
        if critical:
            if self._lexer_errors:
                self._print_lexer_errors()
            raise error
        self._lexer_errors.append(error)

    def on_parser_error(self, critical: bool, error: BaseError):
        if critical:
            if self._parser_errors:
                self._print_parser_errors()
            raise error
        self._parser_errors.append(error)

    def _print_lexer_errors(self):
        print("Lexer errors:")
        for e in self._lexer_errors:
            print(e)

    def _print_parser_errors(self):
        print("Parser errors:")
        for e in self._parser_errors:
            print(e)

    @property
    def lexer_errors(self):
        return self._lexer_errors

    @property
    def parser_errors(self):
        return self._parser_errors
