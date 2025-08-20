from types import NoneType
from dataclasses import dataclass

from interpreter.visitation_result.value_vr import ValueVR


@dataclass
class NullVR(ValueVR):
    type = NoneType
    value = None
