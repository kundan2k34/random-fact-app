import requests

file_name = "facts.txt"

url = "https://uselessfacts.jsph.pl/api/v2/facts/random"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    fact = data["text"]

    print("\nRandom Fact:\n")
    print(fact)

    # Save fact in txt file
    with open(file_name, "a") as file:
        file.write(fact + "\n")

    print("\nFact saved in facts.txt")

else:
    print("Failed to fetch fact.")