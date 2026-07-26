# import re
# import sys

# pattern = r"^(\S+)\s([A-Z]+)\s(.*)$"

# for raw in sys.stdin:
#     line = raw.rstrip("\n").strip()
#     if not line:
#         continue
#     # TODO: parse `line` as "<TIMESTAMP> <LEVEL> <MSG...>" (MSG may contain
#     # spaces) and print "ts=<TIMESTAMP> level=<LEVEL> msg=<MSG>".
#     if match := re.fullmatch(pattern, line):
#         timestamp = match.group(1)
#         level = match.group(2)
#         msg = match.group(3)
#         print(f"ts={timestamp} level={level} msg={msg}")


# import sys, hashlib

# for raw in sys.stdin:
#     line = raw.rstrip("\n").strip()
#     if not line:
#         continue
#     # TODO: split `line` into "key=value" pairs, sort them, join back with
#     # commas, SHA-256 hash the joined string, and print the first 16 hex
#     # characters of the digest.
#     tokens = line.split(",")

#     def sort_by_label(s):
#         return s.split("=")[0]

#     tokens.sort(key=sort_by_label)
#     joined = ",".join(tokens)
#     digest = hashlib.sha256(joined.encode()).hexdigest()
#     print(digest[:16])


import sys
from collections import namedtuple

LogEntry = namedtuple("LogEntry", ["timestamp", "message"])

batch = []
BATCH_SIZE = 5


def print_batch():
    if batch:
        print(f"BATCH {len(batch)} {batch[0].timestamp}-{batch[-1].timestamp}")


for raw in sys.stdin:
    line = raw.rstrip("\n")
    if not line:
        continue

    tokens = line.split()
    entry = LogEntry(int(tokens[0]), " ".join(tokens[1:]))

    if len(batch) == BATCH_SIZE:
        print_batch()
        batch.clear()
    if batch and entry.timestamp - batch[0].timestamp > 1000:
        print_batch()
        batch.clear()

    batch.append(entry)

print_batch()
