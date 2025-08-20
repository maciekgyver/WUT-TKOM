from io import StringIO

from error_handler.error_handler import ErrorHandler
from lexer.lexer import Lexer
from lexer.source import Source
from parser.parser import Parser
from visitors.interpreter_visitor import InterpreterVisitor
from sys import argv


def main():
    if len(argv) != 2:
        print("File name not specified")
        return
    try:
        stream = open(argv[1], "r", encoding="utf-8")
    except FileNotFoundError:
        print("File does not exist!")
        return
    source = Source(stream)
    error_handler = ErrorHandler()
    lexer = Lexer(source, error_handler)
    parser = Parser(lexer, error_handler)
    program = parser.parse()

    output = StringIO()
    interpreter = InterpreterVisitor(error_handler, output.write)
    program.accept(interpreter)
    print(output.getvalue())


if __name__ == "__main__":
    main()
