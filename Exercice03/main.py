words = ["python", "programmation", "langage", "ordinateur", "apprentissage"]

voyelles = "aeiouyAEIOUY"

result = [
    (word, sum(1 for letter in word if letter in voyelles))
    for word in words
]

print(result)
