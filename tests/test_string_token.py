import pytest
from io import StringIO

from lexer.lexer import Lexer
from lexer.source import Source
from error_handler.error_handler import ErrorHandler
from lexer.token_type import TokenType
from error_handler.lexer_errors import UnexpectedEndOfFileError


def test_string_token():
    text = '"fooo"'
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.STRING
    assert token.value == "fooo"
    assert token.position.col == 1
    assert token.position.line == 1


def test_empty_string_token():
    text = '""'
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.STRING
    assert token.value == ""
    assert token.position.col == 1
    assert token.position.line == 1


def test_string_newline_token():
    text = '"fooo\\n"'
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.STRING
    assert token.value == "fooo\n"
    assert token.position.col == 1
    assert token.position.line == 1


def test_string_string_end_escape_token():
    text = '"fooo\\""'
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.STRING
    assert token.value == 'fooo"'
    assert token.position.col == 1
    assert token.position.line == 1


def test_string_polish_token():
    text = '"zażółć gęślą jaźń"@'
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.STRING
    assert token.value == "zażółć gęślą jaźń"
    assert token.position.col == 1
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.CONCAT
    assert token.position.col == 20
    assert token.position.line == 1


def test_string_not_closed():
    text = '"fooo'
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    with pytest.raises(UnexpectedEndOfFileError):
        lexer.next_token()


def test_string_not_closed2():
    text = '"abc\\'
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    with pytest.raises(UnexpectedEndOfFileError):
        lexer.next_token()
