"""How big should the Alchemy Table be? Tables of 3 x 3 regions, the centre region empty.
Each outer region's squares are split by distance from the middle into inner, middle and
outer layers. Counts what the ten prototype plants reach, plain and with the later tool
that doubles one (or two) Ingredients' elements."""
import itertools, numpy as np, plants as P
ings = np.array([q for _, q in P.ingredients()])
tri = np.array(list(itertools.combinations(range(len(ings)), 3)))
base = ings[tri]
CASES = {
    "the ten plants as they are": base.mean(axis=1),
    "one Ingredient doubled": np.concatenate([(base.sum(axis=1) + base[:, k]) / 3 for k in range(3)]),
    "two Ingredients doubled": np.concatenate([(base.sum(axis=1) + base[:, a] + base[:, b]) / 3 for a, b in [(0, 1), (0, 2), (1, 2)]]),
}
def study(N):
    R = N // 3; half = N / 2
    ring = lambda ix, iy: max(abs(ix - (N - 1) / 2), abs(iy - (N - 1) / 2))   # square's distance from the middle, in squares
    outer_rings = [r for r in range(N // 2 + 1) if r > R // 2]
    per = len(outer_rings) / 3
    def layer_of(r):
        if r <= R // 2: return 0
        return 1 + min(2, int((r - R // 2 - 1) / per))
    L = np.array([[layer_of(ring(ix, iy)) for ix in range(N)] for iy in range(N)])
    tot = {k: int((L == k).sum()) for k in range(4)}
    print(f"\n=== {N} x {N}: 3 x 3 regions of {R} x {R}, empty centre of {tot[0]} squares; outer layers: inner {tot[1]}, middle {tot[2]}, outer {tot[3]} squares ===")
    for name, c in CASES.items():
        sq = np.floor(c + half).astype(int)
        on = (sq >= 0).all(axis=1) & (sq < N).all(axis=1)
        lay = np.full(len(c), -1); lay[on] = L[sq[on, 1], sq[on, 0]]
        reached = {k: len(set(map(tuple, sq[on & (lay == k)]))) for k in (1, 2, 3)}
        print(f"  {name:27s} centre (nothing) {np.mean(lay == 0):4.0%} | off the table {np.mean(lay == -1):3.0%} | reached: inner {reached[1]:3d}/{tot[1]}, middle {reached[2]:3d}/{tot[2]}, outer {reached[3]:3d}/{tot[3]}")
if __name__ == "__main__":
    for N in (21, 27, 33):
        study(N)
