from typing import Deque, Dict, Optional
from collections import deque

from error_handler.interpreter_errors import (
    MaxStackSizeExceeded,
    VariableDoesNotExistError,
)
from error_handler.parser_errors import MultipleFunctionsWithSameName
from interpreter.build_in.build_in_functions_parser import BuildInFunctionsParser
from interpreter.build_in.build_in_variables_parser import BuildInVariablesParser
from interpreter.function_call_context import FunctionCallContext
from interpreter.params import MAX_STACK_SIZE
from interpreter.scope import Scope
from interpreter.variable import Variable
from parser.function_definition import FunctionDefinition


class Environment:
    def __init__(self):
        self._global_context = self._prepare_global_context()
        self._contexts: Deque[FunctionCallContext] = deque([])
        self._fun_definitions = BuildInFunctionsParser.get_build_in_functions()

    @staticmethod
    def _prepare_global_context():
        var_list = BuildInVariablesParser.get_build_in_variables()
        global_context = FunctionCallContext("global")
        for name, var in var_list.items():
            global_context.add_variable(var, name)
        return global_context

    @property
    def fun_definitions(self) -> Dict[str, FunctionDefinition]:
        return self._fun_definitions

    def add_context(self, context: FunctionCallContext) -> None:
        if len(self._contexts) > MAX_STACK_SIZE:
            raise MaxStackSizeExceeded
        self._contexts.append(context)

    def pop_context(self) -> FunctionCallContext:
        return self._contexts.pop()

    def last_context(self) -> FunctionCallContext:
        return self._contexts[-1]

    def get_variable(self, name) -> Optional[Variable]:
        if var := self._contexts[-1].get_variable(name):
            return var
        if var := self._global_context.get_variable(name):
            return var

    def add_fun_definitions(
        self, parsed_fun_definitions: Dict[str, FunctionDefinition]
    ) -> None:
        for name, fun_def in parsed_fun_definitions.items():
            if name in self._fun_definitions.keys():
                raise MultipleFunctionsWithSameName
            self._fun_definitions[name] = fun_def

    def get_fun_def(self, name: str) -> FunctionDefinition:
        return self._fun_definitions.get(name)
