from typing import Optional

from error_handler.interpreter_errors import InvalidOperationError
from interpreter.result import Result
from interpreter.visitation_result.float_vr import FloatVR
from interpreter.visitation_result.int_vr import IntVR
from interpreter.visitation_result.string_vr import StringVR
from interpreter.visitation_result.value_vr import ValueVR


class Multiplier:
    def __init__(self, left: ValueVR, right: ValueVR):
        self._left = left
        self._right = right

    def result(self):
        return self._multiply_values()

    def _multiply_values(self) -> Optional[Result]:
        if self._left.type == int:
            return self._multiply_values_first_int()
        elif self._left.type == float:
            return self._multiply_values_first_float()
        elif self._left.type == bool:
            return self._multiply_values_first_bool()
        elif self._left.type == str:
            return self._multiply_values_first_string()

    def _multiply_values_first_int(self) -> Optional[Result]:
        if self._right.type == int:
            return Result(IntVR(self._left.value * self._right.value))
        elif self._right.type == float:
            return Result(FloatVR(float(self._left.value) * self._right.value))
        elif self._right.type == bool:
            return Result(IntVR(self._left.value * int(self._right.value)))
        elif self._right.type == str:
            try:
                return Result(IntVR(self._left.value * int(self._right.value)))
            except ValueError:
                try:
                    return Result(FloatVR(self._left.value * float(self._right.value)))
                except ValueError:
                    return

    def _multiply_values_first_float(self) -> Optional[Result]:
        try:
            return Result(FloatVR(self._left.value * float(self._right.value)))
        except ValueError:
            return

    def _multiply_values_first_bool(self) -> Optional[Result]:
        if self._right.type == int:
            return Result(IntVR(int(self._left.value) * self._right.value))
        elif self._right.type == float:
            return Result(FloatVR(float(self._left.value) * self._right.value))
        elif self._right.type == bool:
            return Result(IntVR(self._left.value * self._right.value))
        elif self._right.type == str:
            try:
                return Result(IntVR(self._left.value * int(self._right.value)))
            except ValueError:
                try:
                    return Result(FloatVR(self._left.value * float(self._right.value)))
                except ValueError:
                    return

    def _multiply_values_first_string(self) -> Optional[Result]:
        if self._right.type == int:
            return Result(StringVR(self._left.value * self._right.value))
