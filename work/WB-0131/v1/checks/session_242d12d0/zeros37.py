import numpy as np
src = open("comb37_test.py", encoding="utf-8").read().split("\nh = 1 / 1500.0")[0]
exec(compile(src, "c37", "exec"))
sg = np.arange(-8.0, 9.0, 0.05)
v = np.array([xi(complex(s, 0.0)).real for s in sg])
print("real zeros near", [round((sg[i] + sg[i + 1]) / 2, 3) for i in range(len(sg) - 1) if v[i] * v[i + 1] < 0])
z = all_zeros(20.66)
print([complex(round(w.real - 0.5, 4), round(w.imag, 4)) for w in z])
print("argument principle wide", count(20.66, -9.0, 10.0))
