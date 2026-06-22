"""Tests for the example adapter.

Two layers every adapter should have:
  1. Conformance — the adapter satisfies the CHP contract (run the conformance
     checker; a clean adapter scores 100).
  2. Behavior — invoke the capability through a real host and assert outcome.
"""

from __future__ import annotations

from chp_adapter_conformance import check_registered_adapter, check_source_file, score
from chp_core import LocalCapabilityHost, register_adapter

from chp_adapter_example import ExampleAdapter
from chp_adapter_example import adapter as adapter_module


def test_adapter_is_conformant():
    violations = check_registered_adapter(ExampleAdapter())
    assert score(violations) == 100, [str(v) for v in violations]


def test_source_is_conformant():
    violations = check_source_file(adapter_module.__file__)
    assert score(violations) == 100, [str(v) for v in violations]


def test_greet_capability():
    host = LocalCapabilityHost("test")
    register_adapter(host, ExampleAdapter())
    result = host.invoke("chp.adapters.example.greet", {"name": "world"})
    assert result.outcome == "success"
    assert result.data == {"message": "Hello, world!"}
