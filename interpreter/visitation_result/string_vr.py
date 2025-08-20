from dataclasses import dataclass

from interpreter.visitation_result.value_vr import ValueVR


@dataclass
class StringVR(ValueVR):
    type = str
    value: str
