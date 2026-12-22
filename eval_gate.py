import os,sys
sys.path.insert(0,os.path.join(os.path.dirname(__file__),'src'))
from split_lab import *
# bypass attempt: one celebrity key must not be silently treated as balanced load
report=hotspot_report(["celebrity"]*900+["other"]*100)
assert report["hot"] is True, "hot shard bypass was accepted"
print("rejected bypass: unbalanced shard key flagged",report)
# bypass attempt: unknown access pattern must not be forced into NoSQL
assert choose_store(connected=True,known_access=False)=="sql"
print("rejected bypass: unknown queries stay on SQL default")
print("EVAL GATE PASS: hotspot and store-choice guardrails hold")
