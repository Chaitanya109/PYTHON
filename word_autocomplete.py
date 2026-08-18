import random
from collections import defaultdict

text = """
artificial intelligence is the future of technology
artificial intelligence helps machines learn from data
machine learning is a subset of artificial intelligence
deep learning is part of machine learning
"""

words = text.lower().split()

model = defaultdict(list)

for i in range(len(words)-1):
    model[words[i]].append(words[i+1])

def auto_complete(start_word, n=5):
    result = [start_word]
    current = start_word

    for _ in range(n):
        if current not in model:
            break
        current = random.choice(model[current])
        result.append(current)

    return " ".join(result)

print(auto_complete("artificial", 6))
