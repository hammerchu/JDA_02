import random

text = './news.txt'
f = open(text, "r")
print(f.read())

def hammer_task_0():
    '''example function'''

    team = ['hammer', 'billy', 'christina']
    result = random.sample(team, 1)
    return result
  
def contain_vowels(input):
    vowels = 'aeiouAEIOU'
    words = input.split()
    count = 0
    for w in words:
        if any(char in vowels for char in w):
            count += 1
    return count

def encode_paragraph(input, shift):
    'shift means how many letter you want to shift'

    result = ''
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26 + base
            result += chr(shifted)
        else:
            result += char  # Keep spaces and punctuation unchanged
    return result

  
def reverse_entire(input):
    lines = input.split(("\n"))
    reversed_lines = [' '.join(word[::-1] for word in line.split()) for line in lines]
    return '.'.join(reversed_lines)
  
def reverse_characters_in_words(input):
    """
    Reverse the order of characters in each word of the given text.
    Example: 'I am a boy' -> 'I ma a yob'
    """
    words = input.split()
    reversed_words = [word[::-1] for word in words]
    return ' '.join(reversed_words)

if __name__ == "__main__":
    print(hammer())
    print("Total number of words containing at least one vowel:", contain_vowels(text))
    print('Encode paragraph', encode_paragraph(text, 1))
    print("Reverse the entire paragraph", reverse_entire(text))
    print("Reverse the order of character of each word", reverse_characters_in_words(text))
    # Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o u)
    
    # Task-2 - encode the paragraph by shifting the position of each character by a variable value e.g. I am a boy (1) -> J bn b cpz

    # Task-3 - Reverse the entire paragraph line by line e.g. I am a boy -> yob a ma I

    # Task-4 - Reverse the order of character of each word e.g. I am a boy -> I ma a yob
