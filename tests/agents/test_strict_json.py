import math

import pytest

from coscientist.agents.adapter import _args_mapping, _strict_json
from coscientist.agents.schemas import AgentError, ToolArg


def test_strict_json_rejects_overflowing_number_literal() -> None:
    with pytest.raises(ValueError, match="nonfinite JSON value: 1e400"):
        _strict_json("1e400")


def test_args_mapping_turns_overflow_literal_into_agent_error() -> None:
    with pytest.raises(AgentError, match="nonfinite JSON value: 1e400"):
        _args_mapping((ToolArg(key="x", value_json="1e400"),))


def test_strict_json_keeps_finite_large_float() -> None:
    value = _strict_json("1.7976931348623157e308")
    assert isinstance(value, float)
    assert math.isfinite(value)
