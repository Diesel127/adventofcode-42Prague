import requests
from collections import defaultdict, deque

def solve(text):
    adj = defaultdict(set)
    for line in text.splitlines():
        if not line:
            continue
        src, _, rest = line.partition("-")
        for dst in filter(None, rest.split(",")):
            adj[src].add(dst)
            adj[dst].add(src)
    dist = {
        node: 0
        for node, neighbors in adj.items()
        if len(neighbors) < 4
    }
    q = deque(dist)
    while q:
        cur = q.popleft()
        for nxt in adj[cur]:
            if nxt not in dist:
                dist[nxt] = dist[cur] + 1
                q.append(nxt)
    return max(dist, key=dist.get)


url = "https://adventofcode.com/2026/day/6/input"

response = requests.get(
    url,
    cookies={"session": "53616c7465645f5fb7a313708573367cd9e69ce281335d8de65a20bb6e375ac16ec1d006cda73931e18a05451a0de7e48af92527d7aa4d1871d6d0b2b748fe2c"}
)

response.raise_for_status()

data = response.text
print(solve(data))