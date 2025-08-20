from dataclasses import dataclass

from parser.node import Node


@dataclass
class MatchExpHolder(Node):
    pass

    def accept(self, visitor):
        visitor.visit_match_exp_holder(self)
