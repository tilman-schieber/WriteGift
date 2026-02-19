"""Generate questions: add two 8-bit binary numbers."""

from random import randint

from question import QuestionGenerator
from gift import GiftShortAnswer

# Format an integer as an 8-bit binary string
bin_str = lambda n: f"{n:08b}"


class BinAddition(QuestionGenerator):
    """Binary addition questions (short answer, not multiple choice).

    Presents two 8-bit binary numbers and asks the student to compute
    their sum. The two addends are chosen so that at least one carry
    occurs during addition (verified by checking that a+b != a|b).

    Note: This generator is currently disabled by default.
    """

    name = "binaddition"
    output_file = "gift/binaddition.gift"
    description = "Add two 8-bit binary numbers (short answer)"

    def __init__(self, count: int = 30):
        # Population 64-255 so results stay within 8 bits
        population = range(64, 256)
        super().__init__(population, count)

    def make_question(self, value: int) -> GiftShortAnswer:
        total = value
        # Keep splitting until we find a pair where a carry occurs
        while True:
            a = randint(1, total)
            b = total - a
            # If bitwise OR differs from arithmetic sum, a carry occurred
            if (a + b) != (a | b):
                break

        return GiftShortAnswer(
            title=f"{bin_str(a)} + {bin_str(b)} \\= {bin_str(total)}",
            text=(
                f"Addiere die zwei Bin\u00e4rzahlen <samp>{bin_str(a)}</samp> und "
                f"<samp>{bin_str(b)}</samp><br>\n"
                f"schreibe das Ergebnis als 8-bit Bin\u00e4rzahl "
                f"(z.B. <samp>00100100</samp>)\n"
                f"<pre>{bin_str(a)}\n{bin_str(b)}</pre>"
            ),
            correct=f"={bin_str(total)}",
            text_format="html",
        )
