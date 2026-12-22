"""Count exact reuse of written forms. Python 3.10+, standard library only."""
import argparse
from collections import Counter
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import re

HASH = {
    "IT": "7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5",
    "ZL": "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc",
}
LINE = re.compile(r"<(f\d+[rv]\d*\.\d+),.P.>\s+(.+)")
WORD = re.compile("[a-z]+")


@dataclass(frozen=True)
class Hit:
    locus: str
    position: tuple
    parts: tuple
    middle: str
    result: str

    @property
    def text(self):
        return " ".join(self.parts + ((self.middle,) if self.middle else ()) + (self.result,))


def scan(text, commas=False):
    hits = []
    counts = Counter()
    windows = Counter()
    for row, line in enumerate(text.splitlines()):
        m = LINE.fullmatch(line)
        if not m:
            continue
        # Comments carry no text. Never bridge a drawing, line or uncertain token.
        body = re.sub(r"<![^>]*>", "", m[2])
        if commas:
            body = body.replace(",", ".")
        for segment, run in enumerate(re.split(r"<[-~%$]>|,", body)):
            words = run.split(".")
            counts.update(w for w in words if WORD.fullmatch(w))
            for i in range(len(words)):
                for size in (3, 4):
                    seq = words[i:i+size]
                    if len(seq) != size or not all(WORD.fullmatch(w) for w in seq):
                        continue
                    windows[size] += 1
                    for n in range(2, size):
                        if "".join(seq[:n]) == seq[-1]:
                            hits.append(Hit(m[1], (row, segment, i), tuple(seq[:n]),
                                            seq[n] if n < size-1 else "", seq[-1]))
    return hits, counts, windows


def links(hits):
    return [(a, b) for a in hits for b in hits
            if a.position != b.position and a.result in b.parts]


def report(inputs):
    for reading, text in inputs.items():
        for commas in (False, True):
            hits, counts, windows = scan(text, commas)
            print(reading, "comma as space" if commas else "strict",
                  "windows (3, 4)", windows[3], windows[4])
            for h in hits:
                print(" ", h.locus, h.text, "| occurrences of result:", counts[h.result])
            bases = [h for h in hits if len(h.parts) == 2]
            print("  three-part matches:", len(hits)-len(bases))
            for name, sample in [("A B X AB", [h for h in bases if h.middle]),
                                 ("X optional", bases)]:
                pairs = links(sample)
                used = {a.result for a, b in pairs}
                results = {h.result for h in sample}
                print(" ", name, len(used), "of", len(results), "distinct results reused;",
                      len(pairs), "links;", sum(a.position < b.position for a, b in pairs),
                      "forward in file order")
                for a, b in pairs:
                    print("   ", a.locus, a.result, "->", b.locus, b.result)
                print("   links after excluding one-letter inputs:",
                      len(links([h for h in sample if all(len(p)>1 for p in h.parts)])))


def checks():
    def sample(raw, commas=False):
        return scan("<f1r.1,+P0> " + raw, commas)[0]
    assert not sample("a.b.x.abc")
    assert not sample("a.b.x.a?")
    assert not sample("a.b<->x.ab")
    assert not sample("a.b,x.ab")
    assert len(sample("a.b,x.ab", True)) == 1
    assert not sample("a.b.x\n<f1r.2,+P0> ab")
    assert not scan("<f1r.1,@Lz> a.b.x.ab")[0]
    assert sample("a.b.c.abc")[0].parts == ("a", "b", "c")
    assert not links(sample("a.b.x.ab.c.d.ab.cd"))
    assert not links(sample("a.b.x.ab.abc.d.y.abcd"))
    assert len(links(sample("a.b.x.ab.c.ab.cab"))) == 1
    assert len(links(sample("a.b.x.ab.ab.c.abc"))) == 1


if __name__ == "__main__":
    checks()
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("it", type=Path)
    cli.add_argument("zl", type=Path)
    args = cli.parse_args()
    inputs = {}
    for key, path in [("IT", args.it), ("ZL", args.zl)]:
        data = path.read_bytes()
        if sha256(data).hexdigest() != HASH[key]:
            cli.error(f"{key} does not match the archived input hash")
        inputs[key] = data.decode("latin1")
    report(inputs)
