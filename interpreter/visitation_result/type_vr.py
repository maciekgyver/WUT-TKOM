from dataclasses import dataclass
from typing import Union

from interpreter.visitation_result.value_vr import ValueVR


@dataclass
class TypeVR(ValueVR):
    type = type
    value: Union[type(int), type(float), type(bool), type(str), type(None)]
