"""Exact conversion of compatible linear units. SI prefixes are case sensitive."""
from decimal import Decimal, localcontext
from fractions import Fraction


UNITS = {}


def register(dimension, factor, *symbols):
    for symbol in symbols:
        UNITS[symbol] = dimension, Fraction(factor)


for dimension, base in (("length", "m"), ("mass", "g"), ("frequency", "Hz"),
                        ("power", "W"), ("energy", "J"), ("volume", "l"),
                        ("pressure", "Pa"), ("time", "s"), ("voltage", "V"),
                        ("current", "A"), ("data", "B")):
    for prefix, exp in [("µ", -6), ("m", -3), ("c", -2), ("", 0), ("k", 3), ("M", 6), ("G", 9)]:
        register(dimension, Fraction(10) ** exp, prefix + base)
register("length", 1, "Meter", "Metern")
register("length", 1000, "Kilometer", "Kilometern")
register("mass", 1000000, "t", "Tonnen", "Tonne")
register("mass", 1000, "Kilogramm")
register("volume", 1, "L", "Liter")
register("volume", "0.001", "mL")
register("time", 1, "Sekunde", "Sekunden")
register("time", 60, "min", "Minuten", "Minute")
register("time", 3600, "h", "Stunde", "Stunden")
register("time", 86400, "d", "Tag", "Tage", "Tagen")
register("time", 604800, "Woche", "Wochen")
register("area", 1, "m²")
register("area", 10000, "ha")
register("area", 1000000, "km²")
register("energy", 3600, "Wh")
register("energy", 3600000, "kWh")


def convert(value, source, target):
    if source == target:
        return Fraction(value)
    if source not in UNITS or target not in UNITS:
        from .dimensions import parse
        left,right=parse(source),parse(target)
        if left and right and left[0]==right[0]:
            return Fraction(value)*left[1]/right[1]
        return None
    d1, a = UNITS[source]
    d2, b = UNITS[target]
    return Fraction(value) * a / b if d1 == d2 else None


def render(value):
    """Retain the exact fraction if decimal expansion would lose precision."""
    value = Fraction(value)
    with localcontext() as ctx:
        ctx.prec = 48
        dec = Decimal(value.numerator) / Decimal(value.denominator)
        if Fraction(dec) != value:
            return str(value)
        return format(dec, "f") if dec % 1 else str(int(dec))
