# | Imports
import string

# | Functions
def filter_words(words, skip_words):
    arr = []

    for word in words:
        if word not in skip_words:
            arr.append(word)
    
    return arr

def remove_punct(text):
    no_punct = ""
    for char in text:
        if not (char in string.punctuation):
            no_punct = no_punct + char

    return no_punct

def normalise_input(user_input):
    no_punct = remove_punct(user_input).lower()
    words = no_punct.split()

    return words
