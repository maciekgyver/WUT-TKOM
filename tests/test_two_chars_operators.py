from io import StringIO

from lexer.lexer import Lexer
from lexer.source import Source
from error_handler.error_handler import ErrorHandler
from lexer.token_type import TokenType


def test_equal_token():
    text = "=="
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.EQUAL
    assert token.position.col == 1
    assert token.position.line == 1


def test_notequal_token():
    text = "!="
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.NOTEQUAL
    assert token.position.col == 1
    assert token.position.line == 1


def test_lessequal_token():
    text = "<="
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.LESSEQUAL
    assert token.position.col == 1
    assert token.position.line == 1


def test_moreequal_token():
    text = ">="
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.MOREEQUAL
    assert token.position.col == 1
    assert token.position.line == 1


def test_equal_token_whitespace_before():
    text = " =="
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.EQUAL
    assert token.position.col == 2
    assert token.position.line == 1


def test_equal_token_whitespace_after():
    text = "== "
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.EQUAL
    assert token.position.col == 1
    assert token.position.line == 1
