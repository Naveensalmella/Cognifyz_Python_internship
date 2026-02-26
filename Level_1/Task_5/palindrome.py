def palindrome_checker(word):
    return word == word[::-1]

word = input("Enter a word: ")

if palindrome_checker(word):
    print(f"{word} is a palindrome.")
else:
    print(f"{word} is not a palindrome.")