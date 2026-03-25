# Python Performance Benchmarks 🏎️

Benchmark common Python operations and find the fastest approach. Stop guessing — measure.

## Quick Start

```bash
git clone https://github.com/spinov001-art/python-performance-benchmarks
cd python-performance-benchmarks
python benchmark.py
```

## What It Benchmarks

| Category | Operations Compared |
|----------|-------------------|
| String concat | f-string vs + vs join vs format |
| List creation | comprehension vs map vs loop vs filter |
| Dict operations | get vs setdefault vs defaultdict |
| File reading | read() vs readline() vs readlines() vs Path |
| JSON parsing | json vs orjson vs ujson vs simdjson |
| Sorting | sorted() vs .sort() vs heapq |
| Search | list vs set vs dict lookup |
| Iteration | for loop vs map vs comprehension |

## Sample Output

```
=== Python Performance Benchmarks ===
Python 3.11 | Darwin | Apple M1

String Concatenation (10,000 iterations):
  f-string:     0.82ms  ████████████████████ (fastest)
  str.join:     0.91ms  ██████████████████
  format():     1.24ms  █████████████
  + concat:     3.47ms  ████

List Creation (100,000 items):
  comprehension: 4.2ms  ████████████████████ (fastest)
  map+list:      5.1ms  ████████████████
  for loop:      7.8ms  ██████████

Lookup Speed (1,000,000 items):
  dict:    0.04μs  ████████████████████ (fastest)
  set:     0.04μs  ████████████████████
  list:   45.20μs  █ (1000x slower!)
```

## Related

- [Awesome Free APIs](https://github.com/spinov001-art/awesome-free-apis-2026) — 300+ free APIs
- [Git Commit Analyzer](https://github.com/spinov001-art/git-commit-analyzer) — Commit quality
- [JSON API Mocker](https://github.com/spinov001-art/json-api-mocker) — Mock REST APIs

## License

MIT
