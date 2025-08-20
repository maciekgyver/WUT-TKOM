from io import StringIO

from lexer.lexer import Lexer
from lexer.source import Source
from error_handler.error_handler import ErrorHandler
from lexer.token_type import TokenType


def test_lbrack_token():
    text = "("
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.LBRACK
    assert token.position.col == 1
    assert token.position.line == 1

    token = lexer.next_token()
    assert not token


def test_rbrack_token():
    text = ")"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.RBRACK
    assert token.position.col == 1
    assert token.position.line == 1


def test_lcurlbrack_token():
    text = "{"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.LCURLBRACK
    assert token.position.col == 1
    assert token.position.line == 1


def test_rcurlbrack_token():
    text = "}"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.RCURLBRACK
    assert token.position.col == 1
    assert token.position.line == 1


def test_comma_token():
    text = ","
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.COMMA
    assert token.position.col == 1
    assert token.position.line == 1


def test_dot_token():
    text = "."
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.DOT
    assert token.position.col == 1
    assert token.position.line == 1


def test_semicolon_token():
    text = ";"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.SEMICOLON
    assert token.position.col == 1
    assert token.position.line == 1


def test_colon_token():
    text = ":"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.COLON
    assert token.position.col == 1
    assert token.position.line == 1


def test_assign_token():
    text = "="
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.ASSIGN
    assert token.position.col == 1
    assert token.position.line == 1


def test_less_token():
    text = "<"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.LESS
    assert token.position.col == 1
    assert token.position.line == 1


def test_more_token():
    text = ">"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.MORE
    assert token.position.col == 1
    assert token.position.line == 1


def test_plus_token():
    text = "+"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.PLUS
    assert token.position.col == 1
    assert token.position.line == 1


def test_minus_token():
    text = "-"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.MINUS
    assert token.position.col == 1
    assert token.position.line == 1


def test_mul_token():
    text = "*"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.MUL
    assert token.position.col == 1
    assert token.position.line == 1


def test_div_token():
    text = "/"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.DIV
    assert token.position.col == 1
    assert token.position.line == 1


def test_mod_token():
    text = "%"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.MOD
    assert token.position.col == 1
    assert token.position.line == 1


def test_neg_token():
    text = "!"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.NEG
    assert token.position.col == 1
    assert token.position.line == 1


def test_value_token():
    text = "&"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.VALUE
    assert token.position.col == 1
    assert token.position.line == 1


def test_concat_token():
    text = "@"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.CONCAT
    assert token.position.col == 1
    assert token.position.line == 1


def test_matchholder_token():
    text = "#"
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.MATCHHOLDER
    assert token.position.col == 1
    assert token.position.line == 1


def test_lbrack_token_whitespace_before():
    text = "  ("
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.LBRACK
    assert token.position.col == 3
    assert token.position.line == 1


def test_lbrack_token_whitespace_after():
    text = "( "
    stream = StringIO(text)
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    token = lexer.next_token()
    assert token.token_type == TokenType.LBRACK
    assert token.position.col == 1
    assert token.position.line == 1
