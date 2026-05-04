#Input a sentence and print words in separate lines.
sentence = input("Enter a sentence: ")

words = sentence.split()
i = 0

while i < len(words):
    print(words[i])
    i += 1
