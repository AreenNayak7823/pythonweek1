def count_vowels_consonants(string):
    vowels = 0
    consonants = 0
    for char in string:
        if char.isalpha():
            if char.lower() in 'aeiou':
                vowels += 1
            else:
                consonants += 1
    print("Number of vowels:", vowels)
    print("Number of consonants:", consonants)
text = input("Enter a string: ")
count_vowels_consonants(text)