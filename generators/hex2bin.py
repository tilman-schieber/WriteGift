"""Generate questions: convert hexadecimal numbers to 16-bit binary."""

from question import QuestionGenerator
from gift import GiftQuestion, Answer


def bin_str4(n: int, width: int = 16) -> str:
    """Format n as a binary string with digits grouped in 4-bit nibbles.

    Example:
        >>> bin_str4(0x2858)
        '0010 1000 0101 1000'
    """
    bin_s = f"{n:0{width}b}"
    groups = []
    while bin_s:
        groups.insert(0, bin_s[-4:])
        bin_s = bin_s[:-4]
    return " ".join(groups)


class Hex2Bin(QuestionGenerator):
    """Hexadecimal-to-binary conversion questions.

    Shows a hex number and asks the student to select the matching
    binary representation (displayed in 4-bit nibble groups).
    Distractors are selected using Hamming distance, so they differ
    from the correct answer by only a few bits. No feedback is provided.
    """

    name = "hex2bin"
    output_file = "gift/hex2bin.gift"
    description = "Convert hexadecimal to 16-bit binary"

    def __init__(self, count: int = 40):
        population = range(1, 2**16)
        super().__init__(population, count)

    @staticmethod
    def _hamming_distance(a: int, b: int) -> int:
        """Count the number of differing bits between two integers."""
        return bin(a ^ b).count("1")

    def make_question(self, value: int) -> GiftQuestion:
        distractors_raw = self.generate_distractors(
            value, metric=self._hamming_distance
        )
        return GiftQuestion(
            title=f"{value:x} in {bin_str4(value)} umwandeln",
            text=f"Die Hexadezimalzahl **{value:x}** ist als Bin\u00e4rzahl",
            correct=Answer(bin_str4(value)),
            distractors=[Answer(bin_str4(d)) for d in distractors_raw],
        )
