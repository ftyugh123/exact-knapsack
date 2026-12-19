import os
from bisect import bisect_right


SHIFT = 46  # value sums stay below 2**46 (36 items of at most 10**12)
MASK = (1 << SHIFT) - 1


def subsets(items, cap):
    # Each subset sum is one int, weight << SHIFT | value, so adding an
    # item is a single integer addition and sorting orders by weight.
    limit = (cap << SHIFT) | MASK
    sums = [0]
    for w, v in items:
        delta = (w << SHIFT) | v
        sums += [s + delta for s in sums if s + delta <= limit]
    return sums


def prune(sums):
    sums.sort()
    kept_w, kept_v, best = [], [], -1
    for s in sums:
        v = s & MASK
        if v > best:
            kept_w.append(s >> SHIFT)
            kept_v.append(v)
            best = v
    return kept_w, kept_v


def solve_one(items, cap):
    items = [(w, v) for w, v in items if w <= cap]
    if not items:
        return 0
    if sum(w for w, _ in items) <= cap:
        return sum(v for _, v in items)
    half = len(items) // 2
    left_w, left_v = prune(subsets(items[:half], cap))
    right_w, right_v = prune(subsets(items[half:], cap))
    best = 0
    for w, v in zip(left_w, left_v):
        i = bisect_right(right_w, cap - w) - 1
        total = v + right_v[i]
        if total > best:
            best = total
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next(n for n in sorted(os.listdir(in_dir)) if n.endswith(".in"))
    with open(os.path.join(in_dir, name), "rb") as f:
        nums = list(map(int, f.read().split()))
    idx = 1
    out = []
    for _ in range(nums[0]):
        n, cap = nums[idx], nums[idx + 1]
        idx += 2
        items = [(nums[idx + 2 * i], nums[idx + 2 * i + 1])
                 for i in range(n)]
        idx += 2 * n
        out.append(str(solve_one(items, cap)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
