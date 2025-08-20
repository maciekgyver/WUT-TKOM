from io import StringIO

from lexer.lexer import Lexer
from lexer.source import Source
from error_handler.error_handler import ErrorHandler
from lexer.token_type import TokenType


def test_newline1_token():
    text = "{ \n } \n"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.LCURLBRACK
    assert token.position.col == 1
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.RCURLBRACK
    assert token.position.col == 2
    assert token.position.line == 2


def test_newline2_token():
    text = "{ \r } \r"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.LCURLBRACK
    assert token.position.col == 1
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.RCURLBRACK
    assert token.position.col == 2
    assert token.position.line == 2


def test_newline3_token():
    text = "{ \r\n } \r\n"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.LCURLBRACK
    assert token.position.col == 1
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.RCURLBRACK
    assert token.position.col == 2
    assert token.position.line == 2


def test_newline4_token():
    text = "{ \n\r } \n\r"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.LCURLBRACK
    assert token.position.col == 1
    assert token.position.line == 1

    token = lexer.next_token()
    assert token.token_type == TokenType.RCURLBRACK
    assert token.position.col == 2
    assert token.position.line == 2
