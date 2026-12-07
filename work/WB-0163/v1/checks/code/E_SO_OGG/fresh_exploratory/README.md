# Four exploratory GP programs: separate execution record

These four programs were written and executed during the independent reconstruction before its immutable freeze. Their literal input curves and discriminant lists are contained in the GP source. Original outputs are included. They are exploratory: ellrank can return bounds and search-generated points, while ellsaturation with bound3 is not a full saturation proof. The six-main-theorem proof instead uses exact analytic nonvanishing and independent finite halving certificates.

The earlier nine-program portable package did not execute these four original programs as separate scripts. Its generator did independently regenerate the polclass data. This package and its clean-run receipt document the four original scripts separately.

Run GP2.19.1 from this package root, e.g. gp -q -f -s256000000 code/p06_fresh_rank1.gp. For polclass, output is written to records/p06_fresh_polclass.txt; the other programs print to stdout. The only portability change is the polclass output pathname. Do not execute polclass twice in the same folder because GP write appends.
