from dataclasses import dataclass
from typing import Union


@dataclass
class ValueVR:
    type = type(None)
    value: Union[int, float, bool, str, None, type]
