paragraph = "This is the is practise exercise for this dict and set, set and dict of python is practise."

count = {}

for word in paragraph.lower().split():
    word = word.strip(".,!?:;")
    count[word] = count.get(word, 0) + 1

print(count)

top_3 = sorted(count.items(), key=lambda x: x[1], reverse=True)[:3]

print(top_3)


words = ["apple", "avocado", "banana", "blueberry", "cherry"]
grouped = {}
for word in words:
    first_letter = word[0]
    if first_letter not in grouped:
        grouped[first_letter] = []
    grouped[first_letter].append(word)

print(grouped)

alpha_to_number = {"a":1, "b":2}
number_to_alpha = {}

for key, val in alpha_to_number.items():
    number_to_alpha[val] = key

print(number_to_alpha)


day1 = set(["Alice", "Bob", "Charlie", "Diana"])
day2 = set(["Bob", "Diana", "Eve", "Frank"])

print(f"Both days : {day1 & day2}, only day 1 : {day1-day2}, only 1 day : {day1-day2 | day2-day1}, either day : {day1 | day2}")

response = {"model": "x", "usage": {"input_tokens": 120, "output_tokens": 45},
            "content": [{"type": "text", "text": "Hello!"}]}

per_input_token_cost = 0.25/1000
per_output_token_cost = 1.25/1000

response_in = response.get("usage").get("input_tokens")
response_out = response.get("usage").get("output_tokens")

total_cost = (response_in * per_input_token_cost) + (response_out * per_output_token_cost)

print(total_cost)

















