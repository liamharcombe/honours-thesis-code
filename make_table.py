import sys
import math

def latex_list(int_list):
    if not int_list:
        return r"$\varnothing$"
    return r"$\{" + ", ".join(str(x) for x in int_list) + r"\}$"

def residues_for(p, m):
    reduced = [q for q in range(1, p) if math.gcd(p, q) == 1]
    special = [q for q in reduced if (m % q == 0) or (m % (p - q) == 0)]
    special_set = set(special)
    other = [q for q in reduced if q not in special_set]
    return sorted(special), other

def rows_up_to(max_p, d):
    rows = []
    m = 1
    while True:
        p_minus = d*m - 1
        p_plus  = d*m + 1
        added_any = False

        if p_minus >= 1 and p_minus <= max_p and p_minus % 3 == 0:
            special, other = residues_for(p_minus, m)
            rows.append((p_minus, m, special, other))
            added_any = True
        if p_plus <= max_p and p_plus % 3 == 0:
            special, other = residues_for(p_plus, m)
            rows.append((p_plus, m, special, other))
            added_any = True

        if not added_any and min(p_minus, p_plus) > max_p:
            break
        m += 1

    rows.sort(key=lambda t: t[0])
    return rows

def print_latex_table(max_p, d):
    rows = rows_up_to(max_p, d)

    print(r"\begin{tabular}{r r l l}")
    print(r"\hline")
    print(r"$p$ & $m$ & $\{q:\ \gcd(p,q)=1,\ q\mid m\ \text{or}\ |q-p|\mid m\}$ & other reduced residues \\")
    print(r"\hline")

    for p, m, special, other in rows:
        special_tex = latex_list(special)
        other_tex   = latex_list(other)
        print(f"{p} & {m} & {special_tex} & {other_tex} \\\\")

    print(r"\hline")
    print(r"\end{tabular}")

def main():
    if len(sys.argv) != 3:
        print("Usage: python make_table.py <max_p> <d>", file=sys.stderr)
        print("Example: python make_table.py 50 3", file=sys.stderr)
        sys.exit(1)
    max_p = int(sys.argv[1])
    d = int(sys.argv[2])

    print_latex_table(max_p, d)

if __name__ == "__main__":
    main()
