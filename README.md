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
| **binaddition** | Add two 8-bit binary numbers (currently disabled) |

## Usage

```bash
python main.py
```

This generates `.gift` files in the `gift/` directory, each containing 40 questions. Import these files into Moodle via *Question bank > Import > GIFT format*.

## Project Structure

```
WriteGift/
├── main.py        # Entry point — defines and runs all question generators
├── radix.py       # Number base conversion and explanation utilities
├── sampler.py     # Biased sampling for generating plausible distractors
└── gift/          # Output directory for generated .gift files
```

## How It Works

- **`radix.py`** provides base conversion (`nary`), human-readable polynomial expansion (`explain`), and zero-padding (`width`).
- **`sampler.py`** generates wrong answers that are numerically close to the correct one (using triangular distribution and custom distance metrics like Hamming distance), making questions more challenging.
- **`main.py`** combines these to produce GIFT-formatted questions with LaTeX math notation in the feedback.

## Requirements

Python 3 — no external dependencies.
