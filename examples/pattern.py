#!/usr/bin/env python3
"""Validate node identifiers in a Node-RED flow fixture.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = [{"id":"1","type":"http in"},{"id":"2","type":"http response"}]


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    ids = [node.get("id") for node in data]
    types = sorted(node.get("type", "") for node in data)
    valid = all(ids) and len(ids) == len(set(ids))
    return {"nodes": len(data), "types": types, "valid": valid}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
