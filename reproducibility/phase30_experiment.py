"""Phase 30: exact toy calculations of multivariate information and tensor geometry.
No human or biological observations and no consciousness score.
"""
from fractions import Fraction
from math import log2, sqrt
import json

q = Fraction(1, 10)
# Independent fair M and N; outcome Y=M XOR N XOR E, E~Bernoulli(1/10).
p = {}
for m in (0,1):
    for n in (0,1):
        for y in (0,1):
            e = y ^ m ^ n
            p[(m,n,y)] = Fraction(1,4) * (q if e else 1-q)
assert sum(p.values()) == 1

def entropy(indices):
    dist = {}
    for key, prob in p.items():
        k = tuple(key[i] for i in indices)
        dist[k] = dist.get(k,Fraction(0)) + prob
    return -sum(float(v)*log2(float(v)) for v in dist.values() if v)

def mi(a,b):
    return entropy(a)+entropy(b)-entropy(tuple(dict.fromkeys(a+b)))

im = mi((0,),(2,))
in_ = mi((1,),(2,))
imn = mi((0,1),(2,))
conditional_effect = {}
for n in (0,1):
    conditional_effect[str(n)] = {
        'P_Y1_do_M0': float(q if (0^n)==0 else 1-q),
        'P_Y1_do_M1': float(q if (1^n)==0 else 1-q)
    }
# Tensor of the conditional output law, rows Y, columns (M,N).
T = [[p[(m,n,y)]/Fraction(1,4) for m in (0,1) for n in (0,1)] for y in (0,1)]
# Elementary rank of the 2 x 4 flattening using a minor.
minor = T[0][0]*T[1][1]-T[0][1]*T[1][0]
assert minor != 0
# Marginal conditional tables P(Y | M), P(Y | N) have equal rows => rank one.
for component in (0,1):
    mat = [[sum(p[key] for key in p if key[component] == a and key[2] == y)/Fraction(1,2) for a in (0,1)] for y in (0,1)]
    assert mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0] == 0
assert abs(im) < 1e-12 and abs(in_) < 1e-12
assert abs(imn-(1+q.numerator/10*0 if False else (1 + float(q)*log2(float(q)) + float(1-q)*log2(float(1-q))))) < 1e-12
# This is the shared-label theorem example, not the XOR tensor's price.
triangle_perimeter = 2+sqrt(2)
shared_label_price = triangle_perimeter/2
three_independent_edge_wires = triangle_perimeter
result = {
    'model': 'M,N independent fair bits; Y=M XOR N XOR E with P(E=1)=0.1',
    'MI_Y_M_bits': im,
    'MI_Y_N_bits': in_,
    'MI_Y_MN_bits': imn,
    'best_accuracy_single_component': 0.5,
    'best_accuracy_joint': 0.9,
    'joint_conditional_tensor_Y_rows_MN_columns': [[float(v) for v in row] for row in T],
    'joint_tensor_flattening_rank': 2,
    'single_component_marginal_tensor_rank': 1,
    'causal_conditional_P_Y1': conditional_effect,
    'geometric_example_sites': [[0,0],[1,0],[0,1]],
    'shared_label_geometric_price': shared_label_price,
    'three_edge_wires_geometric_price': three_independent_edge_wires,
    'geometry_note': 'Two distinct tensors and informational structures; not a biological or thermodynamic cost.',
    'scope': 'Exact stipulated toy calculations only; no consciousness measurement.'
}
with open('/mnt/data/phase30_results.json','w') as f:
    json.dump(result,f,indent=2)
print(json.dumps(result, indent=2))