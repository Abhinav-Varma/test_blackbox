from typing import List, Literal, Optional, Union, Dict
from pydantic import BaseModel


class SplitRule(BaseModel):
    rule: Literal["split"]
    length: int
    parts: Optional[int] = None


class PascalRule(BaseModel):
    rule: Literal["pascal"]


class CamelRule(BaseModel):
    rule: Literal["camel"]


class RemoveRule(BaseModel):
    rule: Literal["remove"]
    characters: Optional[bool] = None


class LookupRule(BaseModel):
    rule: Literal["lookup"]
    details: Optional[bool] = None


RuleType = Union[
    SplitRule,
    PascalRule,
    CamelRule,
    RemoveRule,
    LookupRule
]


class RuleItem(BaseModel):
    field: str
    rule: str
    params: Dict

    def to_rule_object(self) -> RuleType:
        """ Dynamically convert generic rule->specific Pydantic rule model. """
        mapping = {
            "split": SplitRule,
            "pascal": PascalRule,
            "camel": CamelRule,
            "remove": RemoveRule,
            "lookup": LookupRule,
        }
        cls = mapping[self.rule]

        # merge rule name explicitly
        return cls(rule=self.rule, **self.params)


class RuleList(BaseModel):
    rules: List[RuleItem]
