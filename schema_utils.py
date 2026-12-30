"""Parse a 'Table name(col, col)' style DATABASE CONTEXT block."""
import re

SKIP = {"PRIMARY", "FOREIGN", "UNIQUE", "CHECK", "CONSTRAINT"}


def parse_schema(context: str) -> dict:
    schema = {}
    for name, body in re.findall(r"table\s+(\w+)\s*\(((?:[^()]|\([^()]*\))*)\)", context, re.I):
        parts = re.split(r",(?![^()]*\))", body)
        cols = [p.split()[0] for p in parts if p.strip() and p.split()[0].upper() not in SKIP]
        if cols:
            schema[name] = cols
    return schema
