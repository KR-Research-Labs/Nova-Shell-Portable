"""Build the portable static vector table from glove-wiki-gigaword-100.gz."""
import gzip
import hashlib
from pathlib import Path
import sys
import numpy as np

EXPECTED = "4934d4708bf3d65f28fc984dbbfa18af9cbd2505d166a7258a1a957808559b43"


def build(source: Path, target: Path) -> None:
    with source.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != EXPECTED:
            raise ValueError("Unexpected source digest")
    names = []
    vectors = []
    with gzip.open(source, "rt", encoding="utf-8") as stream:
        if next(stream).split() != ["400000", "100"]:
            raise ValueError("Unexpected shape")
        for line in stream:
            word, values = line.rstrip().split(" ", 1)
            if word.isalpha():
                names.append(word)
                vectors.append(np.fromstring(values, sep=" ", dtype=np.float32))
            if len(names) == 160000:
                break
    matrix = np.stack(vectors)
    matrix -= matrix.mean(axis=0)
    # Suppress the common direction shared by frequent, unrelated words.
    _, basis = np.linalg.eigh(matrix.T @ matrix)
    matrix -= (matrix @ basis[:, -2:]) @ basis[:, -2:].T
    matrix /= np.maximum(1e-8, np.linalg.norm(matrix, axis=1, keepdims=True))
    table = np.rint(matrix * 200).clip(-127, 127).astype(np.int8)
    target.write_bytes(b"NSV4" + len(names).to_bytes(4, "little")
                       + table.tobytes() + "\n".join(names).encode())


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]))
