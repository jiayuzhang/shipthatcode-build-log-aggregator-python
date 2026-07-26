from __future__ import annotations

import re
import sys
from collections import Counter
from math import floor
from typing import NamedTuple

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
# import sys
# from collections import namedtuple
# LogEntry = namedtuple("LogEntry", ["timestamp", "message"])
# batch = []
# BATCH_SIZE = 5
# def print_batch():
#     if batch:
#         print(f"BATCH {len(batch)} {batch[0].timestamp}-{batch[-1].timestamp}")
# for raw in sys.stdin:
#     line = raw.rstrip("\n")
#     if not line:
#         continue
#     tokens = line.split()
#     entry = LogEntry(int(tokens[0]), " ".join(tokens[1:]))
#     if len(batch) == BATCH_SIZE:
#         print_batch()
#         batch.clear()
#     if batch and entry.timestamp - batch[0].timestamp > 1000:
#         print_batch()
#         batch.clear()
#     batch.append(entry)
# print_batch()
# import sys
# from dataclasses import dataclass
# @dataclass
# class Chunk:
#     stream_id: str
#     count: int = 0
#     start_ts: int = 0
#     end_ts: int = 0
#     def add(self, log_entry_ts):
#         if self.count == 0:
#             self.start_ts = log_entry_ts
#         self.count += 1
#         self.end_ts = log_entry_ts
#     def clear(self):
#         self.count = self.start_ts = self.end_ts = 0
#     def __str__(self) -> str:
#         return f"{self.stream_id} {self.start_ts} {self.end_ts} {self.count}"
# CHUNK_SIZE = 1000
# logs = {}
# for raw in sys.stdin:
#     line = raw.rstrip("\n")
#     if not line:
#         continue
#     stream_id, ts_ms, message = line.split(maxsplit=2)
#     ts_ms = int(ts_ms)
#     if stream_id in logs:
#         chunk = logs[stream_id]
#         if chunk.count == CHUNK_SIZE or ts_ms - chunk.start_ts > 60000:
#             print(chunk)
#             chunk.clear()
#     else:
#         chunk = Chunk(stream_id)
#         logs[stream_id] = chunk
#     chunk.add(ts_ms)
# for c in sorted(logs.values(), key=lambda x: x.start_ts):
#     if c.count > 0:
#         print(c)
#
#
# import sys
# from dataclasses import dataclass


# @dataclass
# class Stream:
#     id: str
#     labels: dict[str, str]

#     def contains(self, query_labels):
#         return query_labels.items() <= self.labels.items()


# streams = []

# for raw in sys.stdin:
#     line = raw.rstrip("\n").strip()
#     if not line:
#         continue

#     if line.startswith("STREAM"):
#         _, id, keyvals = line.split(maxsplit=2)
#         labels = {k: v for pair in keyvals.split(",") for k, v in [pair.split("=")]}
#         streams.append(Stream(id, labels))
#     elif line.startswith("QUERY"):
#         _, keyvals = line.split(maxsplit=1)
#         labels = {k: v for pair in keyvals.split(",") for k, v in [pair.split("=")]}
#         for s in streams:
#             if s.contains(labels):
#                 print(s.id)


# class Chunk(NamedTuple):
#     stream_id: str
#     start_ts: int
#     end_ts: int

#     def has_overlap(self, start_ts: int, end_ts: int) -> bool:
#         return self.start_ts <= end_ts and self.end_ts >= start_ts


# chunks: list[Chunk] = []
# query = 0

# for raw in sys.stdin:
#     line = raw.rstrip("\n").strip()
#     if not line:
#         continue
#     if line.startswith("CHUNK"):
#         _, stream_id, start_ts, end_ts = line.split(maxsplit=3)
#         chunks.append(Chunk(stream_id, int(start_ts), int(end_ts)))
#     elif line.startswith("QUERY"):
#         _, start_ts, end_ts = line.split(maxsplit=2)
#         start_ts = int(start_ts)
#         end_ts = int(end_ts)
#         ans = []
#         for chunk in chunks:
#             if chunk.has_overlap(start_ts, end_ts):
#                 ans.append(chunk.stream_id)
#         if ans:
#             print(f"{query}: {' '.join(ans)}")
#         else:
#             print(f"{query}:")
#         query += 1

# logs = []

# for raw in sys.stdin:
#     line = raw.rstrip("\n").strip()
#     if not line:
#         continue
#     if line.startswith("LINE"):
#         logs.append(line.split(maxsplit=1)[1])
#     elif line.startswith("FILTER"):
#         _, op, filter_str = line.split(maxsplit=2)
#         for log in logs:
#             if op == "CONTAINS":
#                 if filter_str in log:
#                     print(log)
#             elif op == "EXCLUDES":
#                 if filter_str not in log:
#                     print(log)
#             elif op == "MATCHES":
#                 if re.fullmatch(filter_str, log):
#                     print(log)
#             elif op == "NOMATCH":
#                 if not re.fullmatch(filter_str, log):
#                     print(log)

# counts = Counter()


# for raw in sys.stdin:
#     line = raw.rstrip("\n").strip()
#     if not line:
#         continue
#     ts_ms = int(line)
#     minute_unix = floor(ts_ms / 60000) * 60
#     counts[minute_unix] += 1
# for minute_unix in sorted(counts.keys()):
#     print(f"{minute_unix} {counts[minute_unix]}")

# _, now_ts = input().split(maxsplit=1)
# now_ts = int(now_ts)
# _, rule_str = input().split(maxsplit=1)
# rules = {x: int(y) for pair in rule_str.split(",") for x, y in [pair.split("=")]}

# for raw in sys.stdin:
#     line = raw.rstrip("\n").strip()
#     if not line:
#         continue
#     ts, level, msg = line.split(maxsplit=2)
#     ts = int(ts)
#     if level in rules:
#         if now_ts - rules[level] * 86400000 < ts:
#             print(line)

_, threshold = input().split(maxsplit=1)
threshold = int(threshold)
_, sustain_ms = input().split(maxsplit=1)
sustain_ms = int(sustain_ms)

state = "OK"
pending_since_ms = 0

for raw in sys.stdin:
    line = raw.rstrip("\n").strip()
    if not line:
        continue
    ts_ms, value = line.split(maxsplit=1)
    ts_ms = int(ts_ms)
    value = int(value)

    new_state = state
    if value <= threshold:
        new_state = "OK"
        pending_since_ms = 0
    else:
        if state == "PENDING" and ts_ms - pending_since_ms >= sustain_ms:
            new_state = "FIRING"
            pending_since_ms = 0
        elif state == "OK":
            new_state = "PENDING"
            pending_since_ms = ts_ms

    if new_state != state:
        print(f"{ts_ms} {new_state}")
        state = new_state
