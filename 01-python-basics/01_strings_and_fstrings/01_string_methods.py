"""
STRING METHODS - Practice Questions
Write your code below each question. No solutions provided - figure it out!
"""

# Q1: Given a messy string "  Hello WORLD!!  ", clean it to "hello world"
message = "  Hello WORLD!!  "
stripped_msg = message.strip().lower()
print(stripped_msg, "stripped message")

# Q2: Write code to count how many vowels are in a given sentence
message = 'aeiousdfisuuae'
vowels = 'aeiou'
count = 0

for char in message:
    if char in vowels:
        count += 1

print(count, "vowels count")

# Q3: Given "2024-01-01 ERROR: Model failed to load",
#     extract just the error message part ("Model failed to load")

error_msg = '2024-01-01 ERROR: Model failed to load'
extracted_string_index = error_msg.find('Model failed to load')
extracted_string = error_msg[extracted_string_index:]
print(extracted_string)

# Q4: Take a sentence and reverse the order of its words (not the characters)
sentence = input('enter a sentence: ')
sentence_words = sentence.split()
reversed_sentence_array = []

for i in range(len(sentence_words)):
    reversed_sentence_array.append(sentence_words[len(sentence_words) - 1 - i])

reversed_sentence = " ".join(reversed_sentence_array)
