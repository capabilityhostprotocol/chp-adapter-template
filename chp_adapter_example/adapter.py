"""ExampleAdapter — the smallest useful CHP adapter.

Replace this with your own capability. The contract you must keep:

* Subclass ``BaseAdapter`` and set the ``adapter_*`` class attributes.
* Decorate each capability method with ``@capability(...)`` and an
  ``input_schema`` (validated before your code runs).
* Capability methods are ``async def method(self, ctx, payload) -> dict`` and
  return a JSON-serializable dict. Emit domain events with ``ctx.emit(...)`` —
  they become evidence, replayable by correlation id.

Rename ``chp_adapter_example`` / ``ExampleAdapter`` / the ``example`` entry-point
key (see README) when you start your own adapter.
"""

from __future__ import annotations

from typing import Any

from chp_core import BaseAdapter, capability


class ExampleAdapter(BaseAdapter):
    adapter_id = "chp.adapters.example"
    adapter_name = "Example"
    adapter_description = "A starter CHP adapter — replace with your capability."
    adapter_category = "execution"
    adapter_tags = ["example", "starter"]

    @capability(
        id="chp.adapters.example.greet",
        version="1.0.0",
        description="Return a greeting for the given name.",
        category="execution",
        risk="low",
        input_schema={
            "type": "object",
            "properties": {
                "name": {"type": "string", "description": "Who to greet."},
            },
            "required": ["name"],
            "additionalProperties": False,
        },
        emits=["example_greeted"],
        tags=["example"],
    )
    async def greet(self, ctx: Any, payload: dict) -> dict:
        name = payload["name"]
        # Emit a domain event — this is recorded as evidence and is replayable.
        ctx.emit("example_greeted", {"name": name})
        return {"message": f"Hello, {name}!"}
