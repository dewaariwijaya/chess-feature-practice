# evaluator.py - chess evaluator helpers
# Feature: material_score() for a simple board dict
# Board: {'P': 8, 'N': 2, ...} uppercase = White, lowercase = Black
VALUES = {'P': 1, 'N': 3, 'B': 3, 'R': 5, 'Q': 9, 'K': 0}

def material_score(pieces):
    """Return White minus Black material. Positive favours White."""
    score = 0
    for piece, count in pieces.items():
        value = VALUES[piece.upper()]
        score += value * count if piece.isupper() else -value * count
    return score

# Tiny tests included with the feature — reviewers can run them instantly
assert material_score({'P': 8, 'N': 2, 'B': 2, 'R': 2, 'Q': 1}) == 39
assert material_score({'p': 8, 'q': 1}) == -17
assert material_score({'P': 1, 'p': 1, 'Q': 1}) == 9

print("Starting position:", material_score({'P': 8, 'N': 2, 'B': 2, 'R': 2, 'Q': 1, 'p': 8, 'n': 2, 'b': 2, 'r': 2, 'q': 1}))
print("White up a queen:", material_score({'Q': 1, 'P': 1}))
print("All tests passed — ready to submit as a PR.")
