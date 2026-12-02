import requests


def advent_key(input_data: str) -> int:
    res = 0
    path = "roygbv"
    now_pos = 0
    for char in input_data:
        target = path.index(char)
        distance = (target - now_pos) % 6
        if distance == 0:
            distance = 6
        res += distance
        now_pos = target
    return res


def longest_path(input_data: str) -> int:
    longest_path = ""
    path = "rvbgyo"
    my_dict = {}
    for char in input_data:
        if char in my_dict:
            my_dict[char] += 1
        else:
            my_dict[char] = 1
    for char in path:
        for _ in range(my_dict.get(char, 0)):
            longest_path += char
    res = advent_key(longest_path)

    return res


url = "https://adventofcode.com/2026/day/2/input"

response = requests.get(
    url,
    cookies={"session": "YOUR_SESSION_COOKIE"}
)

response.raise_for_status()
data = response.text.strip()

print(advent_key(data))
print(longest_path(data))
