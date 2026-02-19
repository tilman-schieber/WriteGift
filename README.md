# WriteGift

A Python tool for generating multiple-choice quiz questions about number system conversions in [Moodle GIFT format](https://docs.moodle.org/en/GIFT_format). Questions and feedback are written in German.

## Overview

WriteGift generates question banks that can be directly imported into Moodle. Each question includes one correct answer, three plausible distractors, and detailed feedback explaining the conversion steps.

### Question Types

| Type | Description |
|------|-------------|
| **bin2dec** | Convert 8-bit binary numbers to decimal |
| **dec2bin** | Convert decimal numbers to 8-bit binary |
| **hex2bin** | Convert hexadecimal to 16-bit binary (grouped in nibbles) |
| **complement** | Represent negative numbers in 8-bit two's complement |
| **multibase** | Convert between various bases (2–16) |
| **binaddition** | Add two 8-bit binary numbers (short answer, disabled by default) |

## Usage

```bash
# Generate all default question types
python main.py

# List available question types
python main.py --list

# Generate specific types only
python main.py --type bin2dec dec2bin

# Override the number of questions per type
python main.py --count 20

# Combine options
python main.py --type hex2bin multibase --count 30
```

Output `.gift` files are written to the `gift/` directory. Import them into Moodle via *Question bank > Import > GIFT format*.

## Project Structure

```
WriteGift/
├── main.py                  # CLI entry point (argparse)
├── gift.py                  # GIFT format serialization (GiftQuestion, write_gift)
├── question.py              # QuestionGenerator base class (shared generate loop)
├── radix.py                 # Number base conversion and explanation utilities
├── sampler.py               # Biased sampling for generating plausible distractors
├── generators/              # One module per question type
│   ├── __init__.py          # Generator registry and defaults
│   ├── bin2dec.py           # Binary to decimal
│   ├── dec2bin.py           # Decimal to binary
│   ├── hex2bin.py           # Hexadecimal to binary
│   ├── complement.py        # Two's complement
│   ├── multibase.py         # Multi-base conversions
│   └── binaddition.py       # Binary addition (short answer)
└── gift/                    # Output directory for generated .gift files
```

## Architecture

- **`gift.py`** handles GIFT format serialization. `GiftQuestion` and `GiftShortAnswer` dataclasses represent questions; `write_gift()` writes them to a file.
- **`question.py`** defines `QuestionGenerator`, an abstract base class that handles the shared logic: sampling values from a population, generating distractors, and writing output. Subclasses only implement `make_question(value)`.
- **`generators/`** contains one module per question type. Each is a thin subclass of `QuestionGenerator` that defines the population, answer formatting, and feedback text.
- **`radix.py`** provides base conversion (`nary`), human-readable polynomial expansion (`explain`), and zero-padding (`width`).
- **`sampler.py`** generates wrong answers that are numerically close to the correct one (using triangular distribution and custom distance metrics like Hamming distance), making questions more challenging.

### Adding a New Question Type

1. Create a new file in `generators/`, e.g. `generators/oct2dec.py`.
2. Subclass `QuestionGenerator` and implement `make_question(value)`.
3. Register it in `generators/__init__.py` by adding it to `REGISTRY` (and optionally `DEFAULTS`).

## Requirements

Python 3 — no external dependencies.
