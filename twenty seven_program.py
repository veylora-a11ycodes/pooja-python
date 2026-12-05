# Date: 5-12-2026


# Write a program to create a dictionary of Hindi words with values as their English translation

words = {
    "kursi": "chair",
    "akarshit": "attracted",
    "pani": "water",
    "chai": "tea",
    "kapde": "clothes",
    "kitaab": "book",
    "ghar": "house",
    "dost": "friend",
    "khana": "food",
    "samay": "time",
    "pyaar": "love",
    "sapna": "dream",
    "vidyalaya": "school",
    "shikshak": "teacher",
    "suraj": "sun",
    "chand": "moon",
    "paani": "water",
    "dhanyavaad": "thank you",
    "namaste": "hello",
    "khushi": "happiness"
}

# Adding more words later using .update() method 
words.update({
    "parivaar": "family",
    "kaam": "work",
    "gaana": "song",
    "khel": "game"
})

# Printing all available Hindi words so the user knows what to type
print("Available Hindi words are:", list(words.keys()))

# Taking input and printing the English meaning
word = input("Enter the word from the list above: ")
print("The English translation is:", words[word])
