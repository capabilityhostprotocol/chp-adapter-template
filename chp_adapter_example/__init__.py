"""chp-adapter-example — a starter CHP capability adapter.

Usage::

    from chp_core import LocalCapabilityHost, register_adapter
    from chp_adapter_example import ExampleAdapter

    host = LocalCapabilityHost()
    register_adapter(host, ExampleAdapter())
    host.invoke("chp.adapters.example.greet", {"name": "world"})
"""

from __future__ import annotations

from .adapter import ExampleAdapter

__all__ = ["ExampleAdapter"]
