# Ask the user for the path to a text file
file_path = input("Enter the path to the text file: ")

# Read the contents of the file
try:
    with open(file_path, 'r') as file:
        contents = file.read()
except FileNotFoundError:
    print("The specified file does not exist")

# Separate into words
words = contents.split()
# print(words)

# Counts total number of words
total_words = len(words)

# Display the most frequent words and their counts
from collections import Counter

# Count the frequency of each word
word_counts = Counter(words)

# Get the most common words (top 10)
# most_common method from Python's Counter class returns a list of tuples (word, count)
most_common = word_counts.most_common(10)

# Print the most common words and their counts
print("Most frequent words and their counts:")
for word, count in most_common:
    print(f"{word}: {count}")
