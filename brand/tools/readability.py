"""Reading level of a script (RULES 137: grade 3 or lower).

usage: py brand/tools/readability.py <script.txt | "text">
Prints the Flesch-Kincaid grade, words per sentence, and every hard word (3+ syllables or on the jargon list).
Numbers said as words ("three hundred million") are fine for kids and are not counted as hard.
Exit code 1 when the grade is above 3.5 or a jargon word is used.
"""
import os, re, sys

JARGON = {"fdic", "insured", "revenue", "statements", "accounting", "ponzi", "scheme", "investors", "investment",
          "fraud", "fraudulent", "convicted", "indicted", "prosecutors", "restitution", "forfeiture", "denomination",
          "assets", "liabilities", "equity", "interest", "apr", "percent", "compound", "dividend", "portfolio",
          "securities", "wire", "transferred", "embezzled", "laundering", "bankruptcy", "plaintiff", "defendant"}
NUMBER_WORDS = {"seventeen", "eighteen", "nineteen", "seventy", "eighty", "ninety", "hundred", "thousand", "million",
                "billion", "trillion", "twenty", "thirty", "forty", "fifty", "sixty", "seventeen", "eleven", "twelve"}


def syllables(w):
    w = w.lower().strip("'")
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))


def main():
    arg = sys.argv[1]
    text = open(arg, encoding="utf8").read() if os.path.exists(arg) else arg
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    words = re.findall(r"[A-Za-z']+", text)
    syl = [syllables(w) for w in words]
    n, s = len(words), max(1, len(sentences))
    grade = 0.39 * n / s + 11.8 * sum(syl) / n - 15.59
    hard = sorted({w for w, k in zip(words, syl) if (k >= 3 and w.lower() not in NUMBER_WORDS) or w.lower() in JARGON},
                  key=str.lower)
    jargon = sorted({w for w in words if w.lower() in JARGON}, key=str.lower)
    print(f"grade {grade:.1f} (target <= 3) · {n} words · {n / s:.1f} words per sentence")
    print("hard words:", ", ".join(hard) or "none")
    if jargon:
        print("JARGON (rewrite in kid words):", ", ".join(jargon))
    sys.exit(1 if grade > 3.5 or jargon else 0)


if __name__ == "__main__":
    main()
