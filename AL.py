# AI Based Word Auto Completion using N-gram Model

import nltk
from nltk.util import ngrams
from collections import defaultdict
import random

# Download tokenizer
nltk.download('punkt')

# Sample training text
text = """
Artificial intelligence is the future of technology.
Artificial intelligence helps machines learn from data.
Machine learning is a part of artificial intelligence.
"""

# Step 1: Tokenization
tokens = nltk.word_tokenize(text.lower())

# Step 2: Create bi-grams (2-grams)
bigrams = list(ngrams(tokens, 2))

# Step 3: Build the language model
model = defaultdict(list)
for w1, w2 in bigrams:
    model[w1].append(w2)

# Step 4: Function to predict next word
def predict_next_word(word):
    word = word.lower()
    if word in model:
        return random.choice(model[word])
    else:
        return "No prediction available"

# Step 5: User Input
user_input = input("Enter a word: ")
prediction = predict_next_word(user_input)

print("Predicted next word:", prediction)
