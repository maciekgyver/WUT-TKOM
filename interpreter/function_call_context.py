from typing import Deque, Optional
from collections import deque

from interpreter.scope import Scope
from interpreter.variable import Variable


class FunctionCallContext:
    def __init__(self, name: str):
        self._scopes: Deque[Scope] = deque([Scope()])
        self._name = name

    def add_scope(self, scope: Scope) -> None:
        self._scopes.append(scope)

    def remove_scope(self) -> None:
        self._scopes.pop()

    def add_variable(self, var: Variable, name: str) -> bool:
        if self._scopes[-1].add_variable(var, name):
            return True
        return False

    def get_variable(self, name: str) -> Optional[Variable]:
        for scope in reversed(self._scopes):
            if var := scope.get_variable(name):
                return var
