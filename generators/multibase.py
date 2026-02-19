"""Generate questions: convert numbers between various bases (2-16)."""

from random import choices, choice, random

from question import QuestionGenerator
from gift import GiftQuestion, Answer
from radix import nary, explain
from sampler import triangular_sample

# Human-readable names for common bases
COMMON_BASES = {2: "bin\u00e4r", 8: "oktal", 10: "dezimal", 16: "hexadezimal"}
RARE_BASES = [3, 4, 5, 6, 7, 9]


def base_name(b: int) -> str:
    """Return a human-readable label for a number base.

    Examples:
        >>> base_name(2)
        'binär (Basis 2)'
        >>> base_name(5)
        'mit Basis 5'
    """
    if b in COMMON_BASES:
        return f"{COMMON_BASES[b]} (Basis {b})"
    return f"mit Basis {b}"


def format_number(n: int, radix: int) -> str:
    """Format a number with its base label.

    Example:
        >>> format_number(255, 16)
        'FF hexadezimal (Basis 16)'
    """
    return f"{nary(n, radix)} {base_name(radix)}"


class MultiBase(QuestionGenerator):
    """Multi-base conversion questions.

    Presents a number in one base and asks the student to identify its
    representation in a different base. Supports common bases (binary,
    octal, decimal, hex) and uncommon ones (3, 4, 5, 6, 7, 9).

    The question base is weighted: decimal is most frequent, followed by
    binary and hex, then octal. Uses triangular sampling for the population
    values, biasing toward smaller numbers.
    """

    name = "multibase"
    output_file = "gift/multibase.gift"
    description = "Convert between various bases (2-16)"

    def __init__(self, count: int = 40):
        population = range(8, 64)
        super().__init__(population, count)

    def sample_values(self) -> list:
        """Use triangular sampling biased toward 18."""
        return triangular_sample(self.population, self.count, center=18)

    def _pick_answer_bases(self, question_base: int, n: int = 5) -> list[int]:
        """Pick n random bases for the answers, excluding the question base.

        80% chance of common base, 20% chance of rare base.
        """
        available_common = {k: v for k, v in COMMON_BASES.items() if k != question_base}
        return [
            choice(list(available_common.keys()))
            if random() < 0.8
            else choice(RARE_BASES)
            for _ in range(n)
        ]

    def make_question(self, value: int) -> GiftQuestion:
        # Choose the base for the question (weighted toward decimal)
        question_base = choices([10, 2, 16, 8], weights=[50, 20, 20, 10])[0]
        number_bases = self._pick_answer_bases(question_base)

        question_text = format_number(value, question_base)
        false_numbers = triangular_sample(
            self.population, 3, value, remove_center=True, log_spread=True
        )

        # For non-decimal questions, show conversion to decimal first
        explain_prefix = (
            ""
            if question_base == 10
            else explain(value, question_base) + f"\\= {value} und <br>"
        )

        # Correct answer
        true_base = number_bases[-1]
        true_answer = format_number(value, true_base)
        true_feedback = (
            f"Richtig! Denn {explain_prefix}$${explain(value, true_base)} \\= {value}$$"
        )

        # Distractors: pair each false number with a different base
        distractors = []
        for fn, b in zip(false_numbers, number_bases):
            distractors.append(
                Answer(
                    format_number(fn, b),
                    f"Falsch, denn {explain_prefix}{explain(fn, b)} \\= {fn}",
                )
            )

        return GiftQuestion(
            title=f"{question_text} umwandeln",
            text=f"Die Zahl {question_text} entspricht der Zahl...",
            text_format="html",
            correct=Answer(true_answer, true_feedback),
            distractors=distractors,
        )
