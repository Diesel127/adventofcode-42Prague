import requests


def advent_key(input_data: list[int]) -> int:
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

    most_common = keys[0] * keys[1] * keys[2]

    least_common = keys[-1] * keys[-2] * keys[-3]

    return (most_common, least_common)


url = "https://adventofcode.com/2026/day/1/input"

response = requests.get(
    url,
    cookies={"session": "YOUR_SESSION_COOKIES"}
)

response.raise_for_status()
data = response.text
numbers = [int(line) for line in data.splitlines()]

print(advent_key(numbers))
