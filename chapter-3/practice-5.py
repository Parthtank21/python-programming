# Take a list of strings and check if a given string exists in the list using conditionals.

words = list(map(str, input("Enter words: ").split()))
print("Entered words are: ", words)

word_to_find = input("Enter word to find: ")

if(word_to_find in words):
    print("Word is available in list")
else:
    print("Word is not available in list")