import json
import sys
import time

max_degree = int(sys.argv[1]) if len(sys.argv) > 1 else 8
RU = PolynomialRing(QQ, 'u')
u = RU.gen()
FU = RU.fraction_field()
Sym = SymmetricFunctions(FU)
p = Sym.power()
s = Sym.schur()
P = Sym.hall_littlewood(t=1/u).P()

def elementary_geometric(length):
    coeff = [RU(1)]
    for i in range(length):
        coeff.append(RU(0))
        for j in range(i+1, 0, -1):
            coeff[j] += u**i * coeff[j-1]
    return coeff

started = time.time()
records = []
negative = None
certificate = None
for degree in range(1, max_degree+1):
    parts = list(Partitions(degree))
    m = len(parts)
    # B: Hall P -> power; A=B^-1: power -> Hall P.
    B = matrix(FU, m, m, lambda i,j: p(P[parts[j]]).coefficient(parts[i]))
    A = B.inverse()
    W = matrix(FU, m, m, lambda i,j: A[i,j]*B[j,i])
    chars = matrix(QQ, m, m, lambda i,j:
                   p(s[parts[i]]).coefficient(parts[j]) * parts[j].centralizer_size())
    T = chars * W.transpose()
    elementary = [elementary_geometric(len(lam)) for lam in parts]
    for i, mu in enumerate(parts):
        coeffs = []
        for j in range(degree+1):
            value = sum(T[i,k]*elementary[k][j]
                        for k in range(m) if j < len(elementary[k]))
            poly = RU(value)
            coeffs.append({str(a):str(c) for a,c in enumerate(poly.list()) if c})
            bad = [(a,c) for a,c in enumerate(poly.list()) if c < 0]
            if bad and negative is None:
                negative = {'degree':degree,'mu':[int(a) for a in mu],'j':j,
                            'negative_terms':[(a,str(c)) for a,c in bad],
                            'polynomial':str(poly)}
                print('FIRST_NEGATIVE '+json.dumps(negative), flush=True)
                LU = LaurentPolynomialRing(QQ, 'u')
                certificate = []
                for length in range(1,degree+1):
                    projector = sum(T[i,k] for k in range(m)
                                    if len(parts[k]) == length)
                    contribution = LU(projector) * LU(elementary_geometric(length)[j]) if j <= length else LU(0)
                    certificate.append({'length':length,
                        'contracted_projector_laurent':str(LU(projector)),
                        'constant_contribution':str(contribution[0])})
        records.append({'degree':degree,'mu':[int(a) for a in mu],'signed_xi_coefficients':coeffs})
    print('DONE '+json.dumps({'degree':degree,'partitions':m,
                            'elapsed':time.time()-started,'negative':negative}),flush=True)
    if negative is not None:
        break

outpath = __file__.replace('.sage.py','').replace('.sage','')+'_result.json'
with open(outpath,'w') as f:
    json.dump({'definition':'signed_xi_coefficients[j]=(-1)^j [xi^j] X_mu(xi;0,u)',
               'first_negative':negative,'certificate':certificate,'records':records},f,indent=2)
print('OUTPUT '+outpath,flush=True)
