"""Independent spectral normalization and signs, with large finite integration radius."""
import json
from pathlib import Path

import numpy as np
from scipy.integrate import simpson
from scipy.optimize import brentq
from scipy.special import spherical_jn


radius = 3000.0
frequencies = np.linspace(0.0, radius, 60001)
orders = np.arange(4)
basis = np.array([1j**j * np.sqrt((2*j+1)/np.pi) * spherical_jn(j, frequencies) for j in orders])
half = np.array([[simpson(row.conj()*col, x=frequencies) for col in basis] for row in basis])
half_two = np.linalg.eigvalsh(half[:2, :2])
exact = 0.5 + np.array([-1, 1])*np.sqrt(3)/(2*np.pi)
profile_masses = [float(2*np.trace(half[:m, :m]).real) for m in range(1, 5)]
assert np.max(abs(half_two-exact)) < 2e-4
assert np.max(abs(np.array(profile_masses)-np.arange(1,5))) < 0.002
half_width = brentq(lambda x: (np.sin(x)/x)**2-0.5, 0.1, 3.0)
results = {'method': 'Composite Simpson over positive-frequency unitary Fourier Legendre columns, 60000 subintervals; exact double-root comparison by j1=-j0-prime.', 'finite_frequency_radius':radius, 'normalized_absorption_areas_m1_to_m4':profile_masses, 'double_zero_halfspace_eigenvalues_integral':half_two.tolist(), 'double_zero_halfspace_eigenvalues_exact':exact.tolist(), 'double_zero_central_factor_at_one_half':float(np.prod(1-exact)), 'simple_line_scaled_full_width':float(2*half_width)}
Path(__file__).with_suffix('.json').write_text(json.dumps(results,indent=2)+'\n')
