"""Generate questions: convert decimal numbers to 8-bit binary."""

from question import QuestionGenerator
from gift import GiftQuestion, Answer
from radix import explain

# Format an integer as an 8-bit binary string
bin_str = lambda n: f"{n:08b}"


class Dec2Bin(QuestionGenerator):
    """Decimal-to-binary conversion questions.

    Shows a decimal number and asks the student to identify the
    corresponding 8-bit binary representation. Distractors are binary
    representations of nearby decimal values.
    """

    name = "dec2bin"
    output_file = "gift/dec2bin.gift"
    description = "Convert decimal to 8-bit binary"

    def __init__(self, count: int = 40):
        population = list(range(1, 64)) + [128, 255]
        super().__init__(population, count)

    def _explain(self, value: int) -> str:
        return f"$${explain(value, 2)} \\= {value}$$"

    def make_question(self, value: int) -> GiftQuestion:
        distractors_raw = self.generate_distractors(value)
        exp = self._explain(value)
        return GiftQuestion(
            title=f"{value} in {bin_str(value)} umwandeln",
            text=f"Die Zahl **{value}** ist als Bin\u00e4rzahl",
            correct=Answer(bin_str(value), f"Richtig! denn {exp}"),
            distractors=[
                Answer(
                    bin_str(d), f"Schreibe {value} als Summe von Zweierpotenzen:{exp}"
                )
                for d in distractors_raw
            ],
        )
