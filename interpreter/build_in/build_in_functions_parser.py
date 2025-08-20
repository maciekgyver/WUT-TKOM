from typing import Dict

from interpreter.build_in.input_function import InputFunction
from interpreter.build_in.print_function import PrintFunction
from interpreter.build_in.type_function import TypeFunction
from lexer.position import Position
from parser.block_statement import BlockStatement
from parser.function_definition import FunctionDefinition
from parser.parameter import Parameter


class BuildInFunctionsParser:
    @staticmethod
    def get_build_in_functions() -> Dict[str, FunctionDefinition]:
        print_fun = PrintFunction(
            position=Position(0, 0),
            buffer="",
            name="print",
            parameters=[],
            block_statement=BlockStatement(Position(0, 0), "", []),
        )
        input_fun = InputFunction(
            position=Position(0, 0),
            buffer="",
            name="input",
            parameters=[Parameter(Position(0, 0), "", name="prompt", is_mutable=False)],
            block_statement=BlockStatement(Position(0, 0), "", []),
        )
        type_fun = TypeFunction(
            position=Position(0, 0),
            buffer="",
            name="type",
            parameters=[
                Parameter(Position(0, 0), "", name="expression", is_mutable=False)
            ],
            block_statement=BlockStatement(Position(0, 0), "", []),
        )
        return {
            print_fun.name: print_fun,
            input_fun.name: input_fun,
            type_fun.name: type_fun,
        }
