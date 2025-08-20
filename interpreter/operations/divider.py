from typing import Optional, Union

from error_handler.interpreter_errors import InvalidOperationError
from interpreter.result import Result
from interpreter.visitation_result.float_vr import FloatVR
from interpreter.visitation_result.int_vr import IntVR
from interpreter.visitation_result.value_vr import ValueVR


class Divider:
    def __init__(self, left: ValueVR, right: ValueVR):
        self._left = left
        self._right = right

    def result(self):
        return self._divide_values()

    def _divide_values(self) -> Optional[Result]:
        if self._left.type == int:
            return self._divide_values_first_int()
        elif self._left.type == float:
            return self._divide_values_first_float()
        elif self._left.type == bool:
            return self._divide_values_first_bool()

    def _divide_values_first_int(self) -> Optional[Result]:
        if self._right.type == int:
            return self._execute_division(self._left.value, self._right.value, IntVR)
        elif self._right.type == float:
            return self._execute_division(
                float(self._left.value), self._right.value, FloatVR
            )
        elif self._right.type == bool:
            return self._execute_division(
                self._left.value, int(self._right.value), IntVR
            )
        elif self._right.type == str:
            try:
                return self._execute_division(
                    self._left.value, int(self._right.value), IntVR
                )
            except ValueError:
                try:
                    return self._execute_division(
                        self._left.value, float(self._right.value), FloatVR
                    )
                except ValueError:
                    return

    def _divide_values_first_float(self) -> Optional[Result]:
        try:
            return self._execute_division(
                self._left.value, float(self._right.value), FloatVR
            )
        except ValueError:
            return

    def _divide_values_first_bool(self) -> Optional[Result]:
        if self._right.type == int:
            return self._execute_division(
                int(self._left.value), self._right.value, IntVR
            )
        elif self._right.type == float:
            return self._execute_division(
                float(self._left.value), self._right.value, FloatVR
            )
        elif self._right.type == bool:
            return self._execute_division(self._left.value, self._right.value, IntVR)
        elif self._right.type == str:
            try:
                return self._execute_division(
                    self._left.value, int(self._right.value), IntVR
                )
            except ValueError:
                try:
                    return self._execute_division(
                        self._left.value, float(self._right.value), FloatVR
                    )
                except ValueError:
                    return

    @staticmethod
    def _execute_division(
        left: Union[int, float],
        right: Union[int, float],
        result_type: Union[type(IntVR), type(FloatVR)],
    ) -> Optional[Result]:
        if right == 0:
            raise ZeroDivisionError
        return Result(result_type(left / right))
