"""Generate questions: represent negative numbers in 8-bit two's complement."""

from question import QuestionGenerator
from gift import GiftQuestion, Answer

# Format an integer as an 8-bit binary string
bin_str = lambda n: f"{n:08b}"


class Complement(QuestionGenerator):
    """Two's complement conversion questions.

    Asks the student to identify the 8-bit two's complement binary
    representation of a negative number (-128 to -1). Feedback explains
    the conversion: represent the positive value in binary, then compute
    the two's complement (256 + negative_value).
    """

    name = "complement"
    output_file = "gift/complement.gift"
    description = "Represent negative numbers in 8-bit two's complement"

    def __init__(self, count: int = 20):
        population = range(-128, 0)
        super().__init__(population, count)

    def make_question(self, value: int) -> GiftQuestion:
        neg = value
        # Two's complement: add 256 to the negative number
        tc = 256 + neg
        distractors_raw = self.generate_distractors(neg)
        distractors_tc = [256 + d for d in distractors_raw]

        exp = (
            f"Die positive Bin\u00e4rzahl {-neg} stellt man als {bin_str(-neg)} dar. "
            f"Das Zweierkomplement davon ist {bin_str(tc)}"
        )
        return GiftQuestion(
            title=f"{neg} im Zweierkomplement als {bin_str(tc)} darstellen",
            text=f"Wie stellt man die negative Zahl **{neg}** im 8-bit Zweierkomplement dar?",
            correct=Answer(bin_str(tc), f"Ja. {exp}"),
            distractors=[Answer(bin_str(d), f"Falsch: {exp}") for d in distractors_tc],
        )
