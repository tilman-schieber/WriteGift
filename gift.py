"""GIFT format serialization for Moodle quiz questions.

Provides a GiftQuestion dataclass and a write_gift() function to produce
.gift files that can be directly imported into Moodle.

For the GIFT format specification, see:
https://docs.moodle.org/en/GIFT_format
"""

from __future__ import annotations
from dataclasses import dataclass, field


@dataclass
class Answer:
    """A single answer option in a multiple-choice question.

    Attributes:
        text: The answer text displayed to the student.
        feedback: Optional feedback shown after the student selects this answer.
    """

    text: str
    feedback: str = ""


@dataclass
class GiftQuestion:
    """A complete multiple-choice question in GIFT format.

    Attributes:
        title: Short title shown in the Moodle question bank.
        text: The question text displayed to the student.
        correct: The correct answer with optional feedback.
        distractors: List of wrong answers with optional feedback.
        text_format: Moodle text format — "markdown", "html", or "plain" (default: "markdown").
    """

    title: str
    text: str
    correct: Answer
    distractors: list[Answer] = field(default_factory=list)
    text_format: str = "markdown"

    def to_gift(self) -> str:
        """Serialize this question to a GIFT-formatted string."""
        lines = [f"::{self.title}::"]

        # Format tag (e.g. [markdown], [html])
        if self.text_format != "plain":
            lines.append(f"[{self.text_format}]{self.text}{{")
        else:
            lines.append(f"{self.text}{{")

        # Correct answer
        lines.append(f"={self.correct.text}")
        if self.correct.feedback:
            lines.append(f"#{self.correct.feedback}")

        # Distractors
        for d in self.distractors:
            lines.append(f"~{d.text}")
            if d.feedback:
                lines.append(f"#{d.feedback}")

        lines.append("}")
        return "\n".join(lines)


@dataclass
class GiftShortAnswer:
    """A short-answer (free text) question in GIFT format.

    Attributes:
        title: Short title shown in the Moodle question bank.
        text: The question text displayed to the student.
        correct: The correct answer text.
        text_format: Moodle text format — "markdown", "html", or "plain" (default: "html").
    """

    title: str
    text: str
    correct: str
    text_format: str = "html"

    def to_gift(self) -> str:
        """Serialize this question to a GIFT-formatted string."""
        lines = [f"::{self.title}::"]
        if self.text_format != "plain":
            lines.append(f"[{self.text_format}]{self.text}")
        else:
            lines.append(self.text)
        lines.append(f"{{{self.correct}}}")
        return "\n".join(lines)


def write_gift(questions: list[GiftQuestion | GiftShortAnswer], path: str) -> None:
    """Write a list of GIFT questions to a file.

    Each question is separated by a blank line, as required by the GIFT format.

    Args:
        questions: List of GiftQuestion or GiftShortAnswer objects.
        path: Output file path (e.g. "gift/bin2dec.gift").
    """
    with open(path, "w") as f:
        for i, q in enumerate(questions):
            if i > 0:
                f.write("\n\n")
            f.write(q.to_gift())
        f.write("\n")
