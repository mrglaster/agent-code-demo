from decimal import Decimal, InvalidOperation


def _dec(x):
    """Convert to Decimal via str() so floats keep their human-readable value:
    Decimal(str(0.6)) == Decimal('0.6'), not Decimal('0.5999...')."""
    if isinstance(x, Decimal):
        return x
    return Decimal(str(x))


def _to_number(d):
    """Return int if Decimal is integral, else float."""
    if d == d.to_integral_value():
        return int(d)
    return float(d)


def add(a, b):
    try:
        return _to_number(_dec(a) + _dec(b))
    except (InvalidOperation, ValueError, TypeError):
        return a + b


def div(a, b):
    if b == 0:
        raise ZeroDivisionError('div by 0')
    try:
        return _to_number(_dec(a) / _dec(b))
    except (InvalidOperation, ValueError, TypeError):
        return a / b


def is_even(n):
    return n % 2 == 0
