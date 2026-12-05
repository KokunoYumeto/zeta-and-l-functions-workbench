# Reproduce the finite rational comparisons

Run Python with NumPy, SciPy and mpmath; set OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1. The inherited independent programs for the seven Gaussian rows, truncated Fourier zero sums, window/full numerator distinction, local residue control, and low-index leakage are in ../../../audits/bcm_continuation/posted_rational_controls. Follow that directory's BUILD.md. This run's outputs have the prefix SER_CONNES_replay_. The two theta and two packet commands use principally different numerical methods.

For the further checks copy the following programs from code into a new directory, change into it, and run the indicated commands. The four December 1 programs retain their original contributor headers; only their machine-specific imports were made relative. The line replay reuses the full Mellin Gram and independently solves the sampled 158-column packet. The period-six replay uses the time concentration kernel and actual raw theta sum with two lower cutoffs.

    python dh_test.py 11 14
    python dh_test.py 20 28
    python periodic_test.py 13
    python leak_test.py
    python SER_CONNES_line_replay.py
    python SER_CONNES_period6.py

Each program writes standard output. Ignore elapsed seconds when comparing the runs. The legacy DH labels “double zero” and “Def” refer respectively to two distinct ordinates at separation 0.008 and to the full Fourier numerator. Compare the corrected manuscript labels. The beta program's hard-coded list stops before the full width-0.1 zero sum. The full theta and zero-packet measurements have different error sources. The tiny values in the absorption table vary between position and frequency discretization by less than 9e-5 in absolute value; the finite 79-zero comparison uses 400 Gauss nodes on [-1,1]. The imprimitive Euler-zero contribution uses all integer translates via a uniformly convergent Fourier series. The outputs are floating-point diagnostics; no interval certificates or missing infinite-spectrum bounds are inferred.

The finite graph and line control by the second reader is SER_CONNES_polar_and_lines.py and its accompanying JSON. All numerical records preserve their separate authors and dates.

The independent full-Mellin verification of the slow last beta row uses python freq_check.py chi-4:10 in the same code directory, with output SER_CONNES_replay_beta_full_mellin.txt.

The second clean replay of the original direct theta quadrature reached all four tests at apertures 4, 6 and 8 for the character of discriminant −4 and exited with signal 9 during the aperture-10 run. The saved partial output is SER_CONNES_direct_beta_to_aperture8.txt. A fresh independent full Mellin calculation finished the aperture-10 row to four decimal places. A bounded-memory direct cross-check is being run separately.

The final direct beta time-panel run is SER_CONNES_replay_beta_time_bounded.txt. To reproduce it from a clean directory, copy SER_CONNES_beta_time_kernel.cpp and SER_CONNES_beta_time_replay.py from code, then run

    c++ -O3 -std=c++17 -fPIC -shared SER_CONNES_beta_time_kernel.cpp -o beta_kernel.so
    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python SER_CONNES_beta_time_replay.py

The first unmodified direct beta replay exhausted the available resources at the last aperture. This version evaluates the same raw odd concentration kernel, actual alternating theta sums, full Gram and Gaussian trace without forming the dense pairwise time convolution array. It integrates Gaussian convolution using the Poisson identity on the indicated frequency grid. The grid's first Gaussian copy lies over 16 log units away from every quadrature-node pair. Doubling the raw cubic interpolation resolution changes the four aperture-10 answers by less than 1.2e-13. All four beta rows were freshly computed.
