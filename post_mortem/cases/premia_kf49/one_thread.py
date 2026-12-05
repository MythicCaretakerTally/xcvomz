# free signals: https://194-242-56-10.sslip.io/m/gh
"""One thread per process for the linear algebra libraries. Import this before numpy."""

import os

for _name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_name, "1")
