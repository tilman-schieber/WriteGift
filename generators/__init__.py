"""Registry of all available question generators.

Import this module to get access to all generator classes and the
REGISTRY dict mapping generator names to their classes.
"""

from generators.bin2dec import Bin2Dec
from generators.dec2bin import Dec2Bin
from generators.hex2bin import Hex2Bin
from generators.complement import Complement
from generators.multibase import MultiBase
from generators.binaddition import BinAddition

# Maps generator name -> class. Used by the CLI to look up generators.
REGISTRY: dict[str, type] = {
    "bin2dec": Bin2Dec,
    "dec2bin": Dec2Bin,
    "hex2bin": Hex2Bin,
    "complement": Complement,
    "multibase": MultiBase,
    "binaddition": BinAddition,
}

# Default generators and their counts (binaddition is disabled by default)
DEFAULTS: dict[str, int] = {
    "bin2dec": 40,
    "dec2bin": 40,
    "hex2bin": 40,
    "complement": 20,
    "multibase": 40,
}

__all__ = [
    "Bin2Dec",
    "Dec2Bin",
    "Hex2Bin",
    "Complement",
    "MultiBase",
    "BinAddition",
    "REGISTRY",
    "DEFAULTS",
]
