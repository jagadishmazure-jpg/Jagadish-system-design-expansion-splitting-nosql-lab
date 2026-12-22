# Splitting the Database and NoSQL Depth Lab

By Aventure Cloud

Offline lab: consistent hashing with virtual nodes, shard-key hotspot checks, and tiny key-value, document, wide-column and graph stores.

## Run (offline, standard library only)

```bash
python3 src/demo.py
python3 eval_gate.py
~/.local/bin/uv run --with pytest python -m pytest -q
```

## Real output

Demo (`python3 src/demo.py`):

```text
distribution: {'shard-a': 1029, 'shard-b': 1063, 'shard-c': 992, 'shard-d': 916}
consistent hashing moved fraction adding 5th: 0.201
modulo moved fraction 4 to 5: 0.795
hotspot: {'top_key': 'celebrity', 'share': 0.6, 'hot': True}
kv: {'user': 'Asha'}
documents: {'id': 'laptop-1', 'screen': 14} {'id': 'shirt-1', 'fabric': 'cotton'}
wide-column latest 3: [(4, 'message-4'), (3, 'message-3'), (2, 'message-2')]
friends of friends: ['Cara']
store choices: sql key-value graph
```

Evaluation gate (`python3 eval_gate.py`):

```text
rejected bypass: unbalanced shard key flagged {'top_key': 'celebrity', 'share': 0.9, 'hot': True}
rejected bypass: unknown queries stay on SQL default
EVAL GATE PASS: hotspot and store-choice guardrails hold
```

## Honest limits

Denormalization, federation, sharding, range vs hash keys, hotspots, consistent hashing with virtual nodes, four NoSQL families, polyglot persistence, distributed SQL. In-memory models only; no real cluster behaviour is claimed. This lab is a teaching model, not a production system. No cloud resources were created and nothing was deployed.

## Licence

MIT. See LICENSE.
