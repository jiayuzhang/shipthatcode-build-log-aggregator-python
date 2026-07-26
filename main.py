import re
import sys

for raw in sys.stdin:
    line = raw.rstrip("\n").strip()
    if not line:
        continue
    # TODO: parse `line` as "<TIMESTAMP> <LEVEL> <MSG...>" (MSG may contain
    # spaces) and print "ts=<TIMESTAMP> level=<LEVEL> msg=<MSG>".
    pass
