"""Sampling utilities for generating plausible wrong answers (distractors).

Provides two strategies for selecting distractors that are close to the correct
answer, making multiple-choice questions more challenging:

- biased_sample: Draws a random pre-sample, then picks the n values closest
  to the correct answer using a configurable distance metric.
- triangular_sample: Draws n values using a triangular probability distribution
  centered around the correct answer's position in the sequence.
"""

from random import sample, triangular
from functools import partial
from math import log2


def triangular_sample(seq, n, center, remove_center=False, log_spread=False):
    """Sample n items from a sequence, biased toward a center value.

    Uses a triangular probability distribution centered on the position of
    `center` in the sequence. Items closer to the center are more likely
    to be selected, producing distractors that are numerically near the
    correct answer.

    Items are drawn without replacement — each selected item is removed
    from the pool before the next draw.

    Args:
        seq: The source sequence (e.g. a range or list of integers).
        n: Number of items to sample.
        center: The value around which sampling is biased. Must be present in seq.
        remove_center: If True, exclude the center value itself from possible results.
                       Useful when center is the correct answer and should not appear
                       among the distractors.
        log_spread: If True, restrict the sampling window to a logarithmic fraction
                    of the sequence length around the center (len/log2(len) on each side).
                    If False, the entire sequence is eligible.

    Returns:
        A list of n items sampled from seq.

    Raises:
        ValueError: If center is not in seq.
    """
    # convert sequence to list
    lst = list(seq)
    # find the position of the center to use as the bias of the triangular distribution
    bias = lst.index(center)
    # exclude the center from being returned
    if remove_center:
        lst.remove(center)
    # how far can we deviate from the center
    spread = round(len(lst) / log2(len(lst)))
    max = bias + spread if (bias + spread < len(lst)) and log_spread else len(lst) - 1
    min = bias - spread if (bias - spread > 0) and log_spread else 0
    sample = list()
    for _ in range(0, n):
        random_index = round(triangular(min, max, bias))
        sample.append(lst.pop(random_index))
        max -= 1
    return sample


def biased_sample(pop, n, c, metric=lambda a, b: abs(a - b)):
    """Generate a weighted sample of values close to a center value c.

    Used to generate plausible wrong answers for multiple-choice questions.
    Works by drawing a random pre-sample of half the population, then selecting
    the n values from that pre-sample that are closest to c.

    Args:
        pop: The population to sample from (list or range of numbers).
        n: Number of values to return (i.e. number of distractors).
        c: The correct answer (center value). Will be excluded from results.
        metric: Distance function(a, b) -> number. Defaults to absolute difference.
                Can be replaced, e.g. with Hamming distance for binary questions.

    Returns:
        A list of n values from pop that are close to c but not equal to c.

    Raises:
        ValueError: If the population is too small to draw n values.
    """
    PSS_DIVISOR = 2
    ret = list()
    # Interpret parameter as list (convenient for ranges)
    pop = list(pop)
    # Remove the center value c
    pop.remove(c)
    # presample size
    pss = len(pop) // PSS_DIVISOR
    if pss < n:
        raise ValueError(
            f"Maximale Stichprobengröße für Listen der Länge {len(pop) + 1} ist {pss}"
        )
    # draw a presample of pss values
    ps = sample(pop, pss)
    # pick the n values closest to the correct answer
    for i in range(0, n):
        fn = min(ps, key=partial(metric, c))
        ps.remove(fn)
        ret.append(fn)
    return ret
