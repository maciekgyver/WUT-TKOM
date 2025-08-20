from typing import Dict, Optional


from interpreter.variable import Variable


class Scope:
    def __init__(self):
        self._variables: Dict[str, Variable] = dict()

    def add_variable(self, var: Variable, name: str) -> bool:
        if name in self._variables.keys():
            return False
        self._variables[name] = var
        return True

    def get_variable(self, name: str) -> Optional[Variable]:
        return self._variables.get(name)
