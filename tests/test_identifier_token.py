from io import StringIO

from error_handler.error_handler import ErrorHandler
from lexer.lexer import Lexer
from lexer.source import Source
from lexer.token_type import TokenType


def test_identifier_token():
    text = "foo_1"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.IDENTIFIER
    assert token.value == "foo_1"
    assert token.position.col == 1
    assert token.position.line == 1


def test_iff_token():
    text = "iff"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.IDENTIFIER
    assert token.value == "iff"
    assert token.position.col == 1
    assert token.position.line == 1
