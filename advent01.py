import requests


def count_key(input_data: list[int]) -> int:
    my_dict = {}

    for item in input_data:
        if item in my_dict:
            my_dict[item] += 1
        else:
            my_dict[item] = 1

    sorted_dict = dict(
        sorted(my_dict.items(), key=lambda x: x[1], reverse=True)
    )

    keys = list(sorted_dict.keys())

    return keys[0] * keys[1] * keys[2]


url = "https://adventofcode.com/2026/day/1/input"

response = requests.get(
    url,
    cookies={"session": "YOUR SESSION COOKIE"}
)

response.raise_for_status()
data = response.text
numbers = [int(line) for line in data.splitlines()]

print(count_key(numbers))
