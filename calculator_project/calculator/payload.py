import json


def _reject_constant(value):
    # Python accepts NaN and Infinity by default, but JSON does not.
    raise ValueError("Invalid JSON number")


def parse_payload(body):
    """Normalize decoder failures so malformed requests receive HTTP 400."""
    try:
        return json.loads(body, parse_constant=_reject_constant)
    except (ValueError, RecursionError) as error:
        raise ValueError("Invalid JSON body") from error
