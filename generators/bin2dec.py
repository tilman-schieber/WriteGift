"""Generate questions: convert 8-bit binary numbers to decimal."""

from question import QuestionGenerator
from gift import GiftQuestion, Answer
from radix import explain

# Format an integer as an 8-bit binary string, e.g. 3 -> '00000011'
bin_str = lambda n: f"{n:08b}"


class Bin2Dec(QuestionGenerator):
    """Binary-to-decimal conversion questions.

    Shows an 8-bit binary number and asks the student to identify
    the corresponding decimal value. Distractors are numerically close
    to the correct answer. Feedback shows the polynomial expansion
    (sum of powers of 2).
    """

    name = "bin2dec"
    output_file = "gift/bin2dec.gift"
    description = "Convert 8-bit binary to decimal"

    def __init__(self, count: int = 40):
        # Numbers 1-63 plus 128 and 255 as edge cases
        population = list(range(1, 64)) + [128, 255]
        super().__init__(population, count)

    def _explain(self, value: int) -> str:
        """Build a LaTeX polynomial expansion for feedback."""
        return f"$${explain(value, 2)} \\= {value}$$"

    def make_question(self, value: int) -> GiftQuestion:
        distractors_raw = self.generate_distractors(value)
        exp = self._explain(value)
        return GiftQuestion(
            title=f"{bin_str(value)} in {value} umwandeln",
            text=f"Die Bin\u00e4rzahl **{bin_str(value)}** entspricht der Dezimalzahl",
            correct=Answer(str(value), f"Richtig! denn {exp}"),
            distractors=[
                Answer(str(d), f"Nein, rechne {exp}") for d in distractors_raw
            ],
        )
