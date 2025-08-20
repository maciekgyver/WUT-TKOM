from dataclasses import dataclass

from interpreter.visitation_result.value_vr import ValueVR


@dataclass
class Variable:
    is_mutable: bool
    value_vr: ValueVR
