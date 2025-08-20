import pytest

from io import StringIO

from lexer.lexer import Lexer
from lexer.source import Source
from error_handler.error_handler import ErrorHandler
from lexer.token_type import TokenType
from error_handler.lexer_errors import (
    IntOverflowError,
    ExponentOverflowError,
    NumberOverflowError,
)


def test_int_token_one_digit():
    text = "1"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.INTEGER
    assert token.value == 1
    assert token.position.col == 1
    assert token.position.line == 1


def test_int_token_multiple_digits():
    text = "123456789"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.INTEGER
    assert token.value == 123456789
    assert token.position.col == 1
    assert token.position.line == 1


def test_int_token_multiple_digits2():
    text = "1000000"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.INTEGER
    assert token.value == 1000000
    assert token.position.col == 1
    assert token.position.line == 1


def test_int_token_zero():
    text = "0"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.INTEGER
    assert token.value == 0
    assert token.position.col == 1
    assert token.position.line == 1


def test_int_token_science_format():
    text = "1e2"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.INTEGER
    assert token.value == 100
    assert token.position.col == 1
    assert token.position.line == 1


def test_int_token_science_format_plus_sign():
    text = "1e+2"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.INTEGER
    assert token.value == 100
    assert token.position.col == 1
    assert token.position.line == 1


def test_int_token_whitespace_before():
    text = " 1"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.INTEGER
    assert token.value == 1
    assert token.position.col == 2
    assert token.position.line == 1


def test_int_token_whitespace_after():
    text = "1   "
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.INTEGER
    assert token.value == 1
    assert token.position.col == 1
    assert token.position.line == 1


def test_invalid_exponent_overflow():
    stream = StringIO("1000000efoo")
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    lexer.next_token()
    assert (
        str(error_handler.lexer_errors[0])
        == "\nInvalidExponentError\nNear Ln: 1, Col: 9:\n1000000ef\n        ^"
    )


def test_int_overflow():
    text = "1000000000000000000000000000000000000000000000000"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    with pytest.raises(IntOverflowError):
        lexer.next_token()


def test_number_overflow():
    text = "1000000000000e100"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    with pytest.raises(NumberOverflowError):
        lexer.next_token()


def test_exponent_overflow():
    text = "1000000e1000000"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    with pytest.raises(ExponentOverflowError):
        lexer.next_token()
