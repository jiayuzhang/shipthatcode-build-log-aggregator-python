import re
import sys

pattern = r"^(\S+)\s([A-Z]+)\s(.*)$"

for raw in sys.stdin:
    line = raw.rstrip("\n").strip()
    if not line:
        continue
    # TODO: parse `line` as "<TIMESTAMP> <LEVEL> <MSG...>" (MSG may contain
    # spaces) and print "ts=<TIMESTAMP> level=<LEVEL> msg=<MSG>".
    if match := re.fullmatch(pattern, line):
        timestamp = match.group(1)
        level = match.group(2)
        msg = match.group(3)
        print(f"ts={timestamp} level={level} msg={msg}")
