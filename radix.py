"""Utility functions for number base conversions and human-readable explanations.

Provides:
- nary: Convert an integer to a string representation in any base (2–36).
- explain: Generate a polynomial expansion showing how a number is composed
  in a given base (e.g. "2·16 + 1·1" for 33 in base 16).
- width: Zero-pad (or truncate) a string to a fixed width.
"""

from string import ascii_uppercase, digits


def nary(i: int, radix: int) -> str:
    """Convert a non-negative integer to its string representation in the given base.

    Uses digits 0-9 and uppercase letters A-Z, supporting bases from 2 to 36.

    Args:
        i: The non-negative integer to convert.
        radix: The target base (2–36).

    Returns:
        The string representation of i in the given base.
        Returns '0' if i is 0.

    Examples:
        >>> nary(255, 16)
        'FF'
        >>> nary(10, 2)
        '1010'
    """
    symbols = digits + ascii_uppercase
    if i == 0:
        return "0"
    nums = []
    while i:
        i, r = divmod(i, radix)
        nums.append(symbols[r])
    return "".join(reversed(nums))


def explain(
    i: int, radix: int, multiply=False, superscript_begin="^", superscript_end=""
) -> str:
    """Generate a human-readable polynomial expansion of a number in the given base.

    Shows how each digit contributes to the total value, e.g. for i=13, radix=2:
    "1·8 + 1·4 + 1" (multiply=True) or "2^3 + 2^2 + 2^0" (multiply=False).

    Zero-valued digits are omitted from the output.

    Args:
        i: The non-negative integer to explain.
        radix: The base in which to express the polynomial.
        multiply: If False (default), show power notation like "2^3".
                  If True, show evaluated powers like "2·8" (i.e. coefficient · base^exponent).
        superscript_begin: String placed before the exponent in power notation (default '^').
        superscript_end: String placed after the exponent in power notation (default '').
                         These two parameters allow custom formatting, e.g. HTML superscripts.

    Returns:
        A string showing the polynomial expansion, terms joined by ' + '.

    Examples:
        >>> explain(13, 2)
        '2^3 + 2^2 + 2^0'
        >>> explain(13, 2, multiply=True)
        '1·8 + 1·4 + 1·1'
    """
    coeff = lambda c: "" if c in {"0", "1"} else c + "\u00b7"
    polynom1 = lambda p: (
        f"{coeff(p[1])}{radix}{superscript_begin}{p[0]}{superscript_end}"
    )
    polynom2 = lambda p: f"{coeff(p[1])}{radix ** p[0]}"
    l = list(enumerate(reversed(nary(i, radix))))
    l = filter(lambda p: p[1] != "0", l)
    l = map(polynom2 if multiply else polynom1, l)
    return " + ".join(l)


def width(s: str, w: int) -> str:
    """Pad or truncate a string to exactly w characters.

    If s is shorter than w, it is left-padded with '0'.
    If s is longer than w, only the last w characters are kept (truncation from the left).

    Args:
        s: The input string (typically a number in some base).
        w: The desired output width.

    Returns:
        A string of exactly w characters.

    Examples:
        >>> width('101', 8)
        '00000101'
        >>> width('1111111111', 8)
        '11111111'
    """
    if len(s) > w:
        return s[-w:]
    else:
        return s.rjust(w, "0")
