"""Run with the two reference builds from the repository."""
import sys
from pathlib import Path
from merge_m2 import candidate

m1, m2 = [Path(f).read_bytes() for f in sys.argv[1:]]
assert candidate(m1) == m2
alt = m1.replace(b'222 M1', b'XX TEST').replace(b'V222-M1', b'VERSION-X')
alt = alt.replace(b'</html>', b'<script>var other=true;</script></html>').replace(b'\n', b'\r\n')
merged = candidate(alt)
assert b'XX TEST' in merged and b'VERSION-X' in merged
assert b'<script>var other=true;</script></html>' in merged
assert b'\n' not in merged.replace(b'\r\n', b'')
assert merged.count(b'function pairedMat(') == 1
for invalid in (m2, merged, m1.replace(b'const previous=director101.frame;', b''),
                alt.replace(b'legLayer(1);legLayer(0);upper(1);torso();', b'legLayer(1);legLayer(0);upper(1);torso();foo();'),
                m1.replace(b'window.signature76?.visible(b,now))return;const ph=q.phase', b'false)return;')):
    try:
        candidate(invalid)
    except ValueError:
        continue
    raise AssertionError('Conflict not detected')
print('Reference match, preservation and conflict checks passed')
