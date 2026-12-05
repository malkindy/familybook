#!/usr/bin/env python3

"""
Verify logical Cover Assembly boundary.

Stage 6 verification that Publisher Cover
assembly contains only logical cover content
and excludes physical production concerns.
"""

from dataclasses import fields

from familybook.publisher.cover_assembly import (
    CoverAssembly,
    CoverComponent,
)


cover_fields = tuple(
    field.name
    for field in fields(CoverAssembly)
)

assert cover_fields == (
    "front_cover",
    "back_cover",
)

component_fields = tuple(
    field.name
    for field in fields(CoverComponent)
)

assert component_fields == (
    "content",
)

print(
    "[PASS] Cover Assembly production boundary"
)