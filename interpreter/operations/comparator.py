from typing import Union, Tuple, Optional

from parser.operators import EqualityOperator, ComparisonOperator
from interpreter.visitation_result.value_vr import ValueVR


class Comparator:
    def __init__(
        self,
        left: ValueVR,
        right: ValueVR,
        operator: Union[EqualityOperator, ComparisonOperator],
    ):
        self._left = left
        self._right = right
        self._operator = operator

    def result(self):
        pass

    def _get_values_to_compare(self) -> Optional[Tuple[any, any]]:
        if self._left.type == int:
            return self._get_values_to_compare_first_int()
        elif self._left.type == float:
            return self._get_values_to_compare_first_float()
        elif self._left.type == bool:
            return self._get_values_to_compare_first_bool()
        elif self._left.type == str:
            return self._get_values_to_compare_first_string()

    def _get_values_to_compare_first_int(self) -> Optional[Tuple[any, any]]:
        if self._right.type == int:
            return self._left.value, self._right.value
        elif self._right.type == float:
            return float(self._left.value), self._right.value
        elif self._right.type == bool:
            return self._left.value, int(self._right.value)
        elif self._right.type == str:
            try:
                return self._left.value, int(self._right.value)
            except ValueError:
                return

    def _get_values_to_compare_first_float(self) -> Optional[Tuple[any, any]]:
        try:
            return self._left.value, float(self._right.value)
        except ValueError:
            return

    def _get_values_to_compare_first_bool(self) -> Optional[Tuple[any, any]]:
        if self._right.type == int:
            return int(self._left.value), self._right.value
        elif self._right.type == float:
            return float(self._left.value), self._right.value
        elif self._right.type == bool:
            return self._left.value, self._right.value
        elif self._right.type == str:
            try:
                return self._left.value, bool(self._right.value)
            except ValueError:
                return

    def _get_values_to_compare_first_string(self) -> Tuple[str, str]:
        return self._left.value, str(self._right.value)
