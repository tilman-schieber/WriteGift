"""Generate multiple-choice quiz questions about number system conversions in Moodle GIFT format.

Each generator function produces a .gift file in the gift/ directory containing
multiple-choice questions with one correct answer and three plausible distractors.
Questions and feedback are in German. The output files can be imported directly
into Moodle via Question bank > Import > GIFT format.

For more on the GIFT format, see: https://docs.moodle.org/en/GIFT_format

Usage:
    python main.py
"""

from string import Template
from random import seed, sample, randint, random, choices, choice
from sampler import biased_sample, triangular_sample
from radix import nary, width, explain

# Format an integer as an 8-bit binary string, e.g. 3 -> '00000011'
bin_str = lambda n: "{0:08b}".format(n)


def bin2dec(count=50):
    """Generate questions: convert an 8-bit binary number to decimal.

    Each question shows a binary number and asks the student to identify
    the corresponding decimal value. Distractors are numerically close
    to the correct answer. Feedback shows the polynomial expansion
    (sum of powers of 2).

    Args:
        count: Number of questions to generate. Must not exceed the
               population size (63 + 2 special values = 65).
    """
    with open("gift/bin2dec.gift", "w") as out:
        seed()
        # GIFT template: $bin = binary representation, $t = correct decimal,
        # $f1/$f2/$f3 = distractors, $t_exp/$f_exp = feedback text
        tbin2dec = Template("""::$bin in $t umwandeln::
    [markdown]Die Binärzahl **$bin** entspricht der Dezimalzahl{
    =$t #$t_exp
    ~$f1 #$f_exp
    ~$f2 #$f_exp
    ~$f3 #$f_exp
    }""")

        # Population: numbers 1-63 plus 128 and 255 as edge cases
        pop = list(range(1, 64)) + [128, 255]

        for t in sample(pop, count):
            f = biased_sample(pop, 3, t)
            exp = "$$" + explain(t, 2) + f" \= {t}$$"
            out.write(
                tbin2dec.substitute(
                    bin=bin_str(t),
                    t=t,
                    f1=f[0],
                    f2=f[1],
                    f3=f[2],
                    t_exp="Richtig! denn " + exp,
                    f_exp="Nein, rechne " + exp,
                )
            )
            out.write("\n\n")


def dec2bin(count=50):
    """Generate questions: convert a decimal number to 8-bit binary.

    Each question shows a decimal number and asks the student to identify
    the corresponding binary representation. Distractors are binary
    representations of nearby decimal values.

    Args:
        count: Number of questions to generate.
    """
    with open("gift/dec2bin.gift", "w") as out:
        # GIFT template: $dec = decimal number, $t = correct binary string,
        # $f1/$f2/$f3 = distractor binary strings
        tdec2bin = Template("""::$dec in $t umwandeln::
    [markdown]Die Zahl **$dec** ist als Binärzahl{
    =$t
    #$t_exp
    ~$f1
    #$f_exp
    ~$f2
    #$f_exp
    ~$f3
    #$f_exp
    }""")
        # Population: numbers 1-63 plus 128 and 255 as edge cases
        pop = list(range(1, 64)) + [128, 255]

        for t in sample(pop, count):
            f = biased_sample(pop, 3, t)
            exp = "$$" + explain(t, 2) + f" \= {t}$$"
            f = list(map(bin_str, f))
            out.write(
                tdec2bin.substitute(
                    dec=t,
                    t=bin_str(t),
                    f1=f[0],
                    f2=f[1],
                    f3=f[2],
                    t_exp="Richtig! denn " + exp,
                    f_exp=f"Schreibe {t} als Summe von Zweierpotenzen:" + exp,
                )
            )
            out.write("\n\n")


def hex2bin(count=50):
    """Generate questions: convert a hexadecimal number to 16-bit binary.

    Each question shows a hex number and asks the student to select the
    matching binary representation (displayed in 4-bit nibble groups).
    Distractors are selected using Hamming distance, so they differ from
    the correct answer by only a few bits.

    Args:
        count: Number of questions to generate.
    """
    with open("gift/hex2bin.gift", "w") as out:
        # GIFT template: $hex = hex string, $t = correct binary (nibble-grouped),
        # $f1/$f2/$f3 = distractor binary strings
        thex2bin = Template("""::$hex in $t umwandeln::
    [markdown]Die Hexadezimalzahl **$hex** ist als Binärzahl{
    =$t
    ~$f1
    ~$f2
    ~$f3
    }""")
        # Full 16-bit population
        pop = range(1, 2**16)
        # Format an integer as a hex string
        hex_str = lambda n: "{:x}".format(n)

        def bin_str4(n, width=16):
            """Format n as a binary string with digits grouped in 4-bit nibbles.

            Example: bin_str4(0x2858) -> '0010 1000 0101 1000'
            """
            bin_s = ("{0:0" + str(width) + "b}").format(n)
            ret = ""
            while bin_s:
                if ret:
                    ret = " " + ret
                ret = bin_s[-4:] + ret
                bin_s = bin_s[:-4]
            return ret

        for t in sample(pop, count):
            # Use Hamming distance so distractors differ by only a few bits
            hamming_distance = lambda a, b: bin(a ^ b).count("1")
            f = biased_sample(pop, 3, t, hamming_distance)
            f = list(map(bin_str4, f))
            out.write(
                thex2bin.substitute(
                    hex=hex_str(t), t=bin_str4(t), f1=f[0], f2=f[1], f3=f[2]
                )
            )
            out.write("\n\n")


def binaddition(count=30):
    """Generate questions: add two 8-bit binary numbers.

    Each question presents two binary numbers and asks the student to
    compute their sum as an 8-bit binary number. The two addends are
    chosen so that at least one carry occurs during addition (verified
    by checking that a+b != a|b).

    Note: This generator is currently disabled in the main execution block.

    Args:
        count: Number of questions to generate.
    """
    with open("gift/binaddition.gift", "w") as out:
        tbinadd = Template("""::$a + $b \= $t::
    [html]Addiere die zwei Binärzahlen <samp>$a</samp> und <samp>$b</samp><br>
    schreibe das Ergebnis als 8-bit Binärzahl (z.B. <samp>00100100</samp>) 
    <pre>$a
    $b</pre>
    {=$t}\n\n""")

        # Population: 64-255 so results stay within 8 bits
        pop = range(64, 256)

        for t in sample(pop, count):
            # Keep generating random splits until we find one where a carry occurs
            happy = False
            while not happy:
                a = randint(1, t)
                b = t - a
                # If bitwise OR differs from arithmetic sum, a carry must have occurred
                happy = (a + b) != (a | b)

            out.write(tbinadd.substitute(t=bin_str(t), a=bin_str(a), b=bin_str(b)))


def complement(count=50):
    """Generate questions: represent a negative number in 8-bit two's complement.

    Each question asks the student to identify the two's complement binary
    representation of a negative number (-128 to -1). Feedback explains
    the conversion process: represent the positive value in binary, then
    compute the two's complement.

    Args:
        count: Number of questions to generate.
    """
    with open("gift/complement.gift", "w") as out:
        # GIFT template: $neg = negative decimal, $t = correct two's complement binary,
        # $f1/$f2/$f3 = distractor binary strings
        tcomplement = Template("""::$neg im Zweierkomplement als $t darstellen::
    [markdown]Wie stellt man die negative Zahl **$neg** im 8-bit Zweierkomplement dar?{
    =$t 
    #$t_exp
    ~$f1 
    #$f_exp
    ~$f2 
    #$f_exp
    ~$f3 
    #$f_exp
    }\n\n""")
        # Population: negative numbers -128 to -1
        pop = range(-128, 0)

        for neg in sample(pop, 20):
            # Two's complement: add 256 to the negative number
            t = 256 + neg
            f = biased_sample(pop, 3, neg)
            f = list(map(bin_str, [256 + x for x in f]))

            exp = f"Die positive Binärzahl {-neg} stellt man als {bin_str(-neg)} dar. Das Zweierkomplement davon ist {bin_str(t)}"
            out.write(
                tcomplement.substitute(
                    neg=neg,
                    t=bin_str(t),
                    f1=f[0],
                    f2=f[1],
                    f3=f[2],
                    t_exp="Ja. " + exp,
                    f_exp="Falsch: " + exp,
                )
            )


def multibase(count=50):
    """Generate questions: convert a number between various bases (2-16).

    Each question presents a number in one base and asks the student to
    identify its representation in a different base. Supports common bases
    (binary, octal, decimal, hex) and uncommon ones (3, 4, 5, 6, 7, 9).
    The question base is weighted: decimal is most frequent, followed by
    binary and hex, then octal.

    Args:
        count: Number of questions to generate.
    """
    with open("gift/multibase.gift", "w") as out:
        # GIFT template: $q = question number with base label,
        # $t = correct answer, $f0/$f1/$f2 = distractors,
        # $texp/$f0exp/$f1exp/$f2exp = feedback with polynomial explanations
        tmultibase = Template("""::$q umwandeln::
    [html]Die Zahl $q entspricht der Zahl...
    {
    =$t
    #$texp
    ~$f0 
    #$f0exp
    ~$f1 
    #$f1exp
    ~$f2 
    #$f2exp
    }\n\n""")
        # Human-readable names for common bases
        common_bases = {2: "binär", 8: "oktal", 10: "dezimal", 16: "hexadezimal"}
        rare_bases = [3, 4, 5, 6, 7, 9]
        base_name = lambda b: (
            common_bases[b] + f" (Basis {b})" if b in common_bases else f"mit Basis {b}"
        )

        def format_number(n, radix):
            """Format a number with its base label, e.g. 'FF hexadezimal (Basis 16)'."""
            return f"{nary(n, radix)} {base_name(radix)}"

        pop = range(8, 64)
        for n in triangular_sample(pop, count, 18):
            local_common_bases = common_bases.copy()
            # Choose the base for the question (weighted toward decimal)
            question_base = choices([10, 2, 16, 8], weights=[50, 20, 20, 10])[0]
            del local_common_bases[question_base]
            # Pick answer bases: 80% chance of common base, 20% chance of rare base
            number_bases = list()
            for _ in range(0, 5):
                base = (
                    choice(list(local_common_bases.keys()))
                    if random() < 0.8
                    else choice(rare_bases)
                )
                number_bases.append(base)
            question_number = format_number(n, question_base)
            false_numbers = triangular_sample(
                pop, 3, n, remove_center=True, log_spread=True
            )

            # Build explanation: for non-decimal questions, show the conversion to decimal first
            explain_question = (
                ""
                if question_base == 10
                else explain(n, question_base) + f"\= {n} und <br>"
            )
            true_base = number_bases[-1]
            true_answer = format_number(n, true_base)
            texp = f"Richtig! Denn {explain_question + '$$' + explain(n, true_base)} \= {n}$$"
            false_answers = list()
            fexp = list()
            for n, b in zip(false_numbers, number_bases):
                false_answers.append(format_number(n, b))
                fexp.append(f"Falsch, denn {explain_question + explain(n, b)} \= {n}")
            values = {
                "q": question_number,
                "t": true_answer,
                "f0": false_answers[0],
                "f1": false_answers[1],
                "f2": false_answers[2],
                "texp": texp,
                "f0exp": fexp[0],
                "f1exp": fexp[1],
                "f2exp": fexp[2],
            }
            out.write(tmultibase.substitute(**values))


# --- Generate question files ---
bin2dec(40)
multibase(40)
hex2bin(40)
# binaddition(40)  # currently disabled
complement(40)
dec2bin(40)
