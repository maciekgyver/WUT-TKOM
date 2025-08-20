from .token_type import TokenType


NO_CONFLICT_ONE_CHAR_OPERATORS = {
    "(": TokenType.LBRACK,
    ")": TokenType.RBRACK,
    "{": TokenType.LCURLBRACK,
    "}": TokenType.RCURLBRACK,
    ",": TokenType.COMMA,
    ".": TokenType.DOT,
    ";": TokenType.SEMICOLON,
    ":": TokenType.COLON,
    "+": TokenType.PLUS,
    "-": TokenType.MINUS,
    "*": TokenType.MUL,
    "/": TokenType.DIV,
    "%": TokenType.MOD,
    "&": TokenType.VALUE,
    "@": TokenType.CONCAT,
    "#": TokenType.MATCHHOLDER,
}

CONFLICT_ONE_CHAR_OPERATORS = {
    "=": TokenType.ASSIGN,
    "<": TokenType.LESS,
    ">": TokenType.MORE,
    "!": TokenType.NEG,
}

TWO_CHAR_OPERATORS = {
    "==": TokenType.EQUAL,
    "<=": TokenType.LESSEQUAL,
    ">=": TokenType.MOREEQUAL,
    "!=": TokenType.NOTEQUAL,
}

KEYWORDS = {
    "or": TokenType.OR,
    "and": TokenType.AND,
    "xor": TokenType.XOR,
    "true": TokenType.TRUE,
    "false": TokenType.FALSE,
    "null": TokenType.NULL,
    "var": TokenType.VAR,
    "const": TokenType.CONST,
    "if": TokenType.IF,
    "elif": TokenType.ELIF,
    "else": TokenType.ELSE,
    "match": TokenType.MATCH,
    "case": TokenType.CASE,
    "default": TokenType.DEFAULT,
    "while": TokenType.WHILE,
    "for": TokenType.FOR,
    "break": TokenType.BREAK,
    "return": TokenType.RETURN,
    "fun": TokenType.FUN,
}
