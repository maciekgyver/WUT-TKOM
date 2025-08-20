from typing import Optional, Tuple

from error_handler.interpreter_errors import InvalidOperationError
from interpreter.operations.comparator import Comparator
from interpreter.result import Result
from parser.operators import EqualityOperator
from interpreter.visitation_result.bool_vr import BoolVR


class EqualityComparator(Comparator):
    def result(self) -> Optional[Result]:
        left, right = self._get_values_to_compare()
        return Result(
            BoolVR(
                (left == right)
                if self._operator == EqualityOperator.EQUAL
                else (left != right)
            )
        )

    def _get_values_to_compare(self) -> Optional[Tuple[any, any]]:
        if self._left.type == int:
            return self._get_values_to_compare_first_int()
        elif self._left.type == float:
            return self._get_values_to_compare_first_float()
        elif self._left.type == bool:
            return self._get_values_to_compare_first_bool()
        elif self._left.type == str:
            return self._get_values_to_compare_first_string()
        elif self._left.type == type:
            return self._get_values_to_compare_first_type()

    def _get_values_to_compare_first_type(self) -> Optional[Tuple[type, type]]:
        if self._right.type != type:
            return
        return self._left.value, self._right.value
