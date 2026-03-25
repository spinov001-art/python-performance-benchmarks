#!/usr/bin/env python3
"""Python Performance Benchmarks"""
import timeit, sys, platform

def bench(name, setup, stmts, n=10000):
    print(f'\n{name} ({n:,} iterations):')
    results = []
    for label, stmt in stmts.items():
        t = timeit.timeit(stmt, setup=setup, number=n)
        results.append((label, t))
    results.sort(key=lambda x: x[1])
    fastest = results[0][1]
    for label, t in results:
        ms = t * 1000
        bar = '█' * max(1, int(20 * fastest / t))
        tag = ' (fastest)' if t == fastest else f' ({t/fastest:.1f}x)'
        print(f'  {label:20s} {ms:8.2f}ms  {bar}{tag}')

print(f'=== Python Performance Benchmarks ===')
print(f'Python {sys.version.split()[0]} | {platform.system()} | {platform.machine()}')

bench('String Concatenation', 'parts = ["hello", "world", "foo", "bar", "baz"]', {
    'f-string': 'f"{parts[0]} {parts[1]} {parts[2]} {parts[3]} {parts[4]}"',
    'join': '" ".join(parts)',
    'format': '"{} {} {} {} {}".format(*parts)',
    '+ concat': 'parts[0]+" "+parts[1]+" "+parts[2]+" "+parts[3]+" "+parts[4]',
})

bench('List Creation', 'data = range(1000)', {
    'comprehension': '[x*2 for x in data]',
    'map+list': 'list(map(lambda x: x*2, data))',
    'for loop': 'r=[]\nfor x in data: r.append(x*2)',
}, n=5000)

bench('Dict Access', 'd = {i: i*2 for i in range(10000)}', {
    'direct []': 'd[5000]',
    '.get()': 'd.get(5000)',
    'in + []': '5000 in d and d[5000]',
})

bench('Lookup: list vs set vs dict', '''
lst = list(range(100000))
st = set(range(100000))
dt = {i:1 for i in range(100000)}
target = 99999''', {
    'list': 'target in lst',
    'set': 'target in st',
    'dict': 'target in dt',
}, n=1000)

bench('Sort', 'import random; data = [random.randint(0,100000) for _ in range(10000)]', {
    'sorted()': 'sorted(data)',
    '.sort() copy': 'data[:].sort()',
}, n=100)

print('\nDone.')
