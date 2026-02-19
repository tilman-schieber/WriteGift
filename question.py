"""Base class for quiz question generators.

QuestionGenerator provides the shared logic for:
- Sampling values from a population
- Generating plausible distractors using biased/triangular sampling
- Building GiftQuestion objects
- Writing output to .gift files

Subclasses only need to define the question-specific behavior:
which population, how to format questions/answers, and how to build feedback.
"""

from __future__ import annotations
from abc import ABC, abstractmethod
from random import sample

from gift import GiftQuestion, GiftShortAnswer, Answer, write_gift
from sampler import biased_sample


class QuestionGenerator(ABC):
    """Base class for multiple-choice question generators.

    Subclasses must implement:
        - make_question(value): Build a GiftQuestion for a given sampled value.

    Subclasses should set:
        - name: Human-readable name for this question type.
        - output_file: Path to the output .gift file.
        - population: The pool of values to sample from.
        - description: Short description for CLI help text.
    """

    name: str = ""
    output_file: str = ""
    description: str = ""

    def __init__(self, population: list | range, count: int = 40):
        """Initialize the generator.

        Args:
            population: Pool of values to sample questions from.
            count: Number of questions to generate. Must not exceed len(population).
        """
        self.population = population
        self.count = count

    def sample_values(self) -> list:
        """Sample `count` values from the population.

        Override this method if you need a different sampling strategy
        (e.g. triangular_sample instead of uniform).

        Returns:
            A list of values to generate questions for.
        """
        return sample(list(self.population), self.count)

    def generate_distractors(self, correct, n: int = 3, metric=None) -> list:
        """Generate n plausible wrong answers near the correct value.

        Args:
            correct: The correct answer value.
            n: Number of distractors to generate.
            metric: Optional distance function for biased_sample.
                    Defaults to absolute difference.

        Returns:
            A list of n distractor values.
        """
        kwargs = {"pop": self.population, "n": n, "c": correct}
        if metric is not None:
            kwargs["metric"] = metric
        return biased_sample(**kwargs)

    @abstractmethod
    def make_question(self, value) -> GiftQuestion | GiftShortAnswer:
        """Build a single GIFT question for the given value.

        This is the only method subclasses must implement. It should:
        1. Compute the correct answer from `value`.
        2. Generate distractors (typically via self.generate_distractors).
        3. Format everything into a GiftQuestion.

        Args:
            value: A value sampled from the population.

        Returns:
            A GiftQuestion or GiftShortAnswer instance.
        """

    def generate(self) -> list[GiftQuestion | GiftShortAnswer]:
        """Run the full generation pipeline and write the output file.

        Returns:
            The list of generated GiftQuestion objects.
        """
        values = self.sample_values()
        questions = [self.make_question(v) for v in values]
        write_gift(questions, self.output_file)
        return questions
