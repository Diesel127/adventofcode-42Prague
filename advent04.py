import requests


def min_instructions(barcode: str) -> int:
    n = len(barcode)

    for k in range(1, n + 1):
        pattern = ['?'] * k

        for i, char in enumerate(barcode):
            pos = i % k

            if char == '?':
                continue

            if pattern[pos] == '?':
                pattern[pos] = char
            elif pattern[pos] != char:
                break
        else:
            return k

    return n


url = "https://adventofcode.com/2026/day/4/input"

response = requests.get(
    url,
    cookies={"session": "your_session_cookie"}
)

response.raise_for_status()

data = response.text.strip().splitlines()
result = sum(min_instructions(barcode) for barcode in data)
print(result)

data = response.text.replace('\n', '').replace('\r', '')
print(min_instructions(data))