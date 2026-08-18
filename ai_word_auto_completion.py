# AI Based Word Auto Completion (Without NLTK)

from collections import defaultdict
import random

# Training text
text = """
artificial intelligence is the future of technology
artificial intelligence helps machines learn
machine learning is part of artificial intelligence
"""

# Tokenization
words = text.lower().split()

# Build bi-gram model
model = defaultdict(list)
for i in range(len(words) - 1):
    model[words[i]].append(words[i + 1])

# Prediction function
def predict_next_word(word):
    word = word.lower()
    if word in model:
        return random.choice(model[word])
    else:
        return "No prediction found"

# User input
user_word = input("Enter a word: ")
print("Predicted next word:", predict_next_word(user_word))
