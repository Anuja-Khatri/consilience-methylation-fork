"""Gompertz growth: one law across oncology and ecology.

A small, standalone check. It states the tumour-growth form and the
population-growth form, renames the symbols of one to the other, and shows the
remainder is exactly zero. No language model, no network, no hidden state.
SymPy is the only dependency.

Run:  python match/gompertz_proof.py
"""
import sympy as sp

# Oncology: the Gompertz growth term of a cancer model.
#   g is the growth rate, x the tumour size, K the carrying capacity, rho the rate constant.
rho, x, K = sp.symbols("rho x K", positive=True)
oncology_rhs = rho * x * sp.log(K / x)

# Ecology: the Gompertz growth law for a population.
#   G is the growth rate, N the population, Kc the carrying capacity, r the rate constant.
r, N, Kc = sp.symbols("r N Kc", positive=True)
ecology_rhs = r * N * sp.log(Kc / N)

# The only difference is the names. Rename the oncology symbols to the ecology ones.
rename = {rho: r, x: N, K: Kc}  # the output name also maps: g -> G
mapped = oncology_rhs.subs(rename)

# Subtract the ecology law. If the two are the same law, this is zero.
remainder = sp.simplify(mapped - ecology_rhs)

print("oncology growth term:      g = " + str(oncology_rhs))
print("ecology growth law:        G = " + str(ecology_rhs))
print("renaming applied:          rho -> r, x -> N, K -> Kc, g -> G")
print("oncology term renamed:         " + str(mapped))
print("remainder after subtracting:   " + str(remainder))

assert remainder == 0, "the two forms did not reduce to each other"
print("")
print("MATCH. The two are the same law under renaming alone. The remainder is 0.")
print("This is the simplest kind of match: a pure renaming, with nothing else changed.")
