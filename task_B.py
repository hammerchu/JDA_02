import random
import pandas as pd
import re

text = 'C:/Users/User/OneDrive/Desktop/JDA/data_privacy/Github/JDA_02/news.txt'
f = open(text, "r", encoding='utf-8')
file_content = f.read()
print(file_content)

def Berry_task_0():
    '''intro function'''

    team = ['Kendrick', 'TC', 'Pheobe']
    result = random.sample(team, 1)
    return result
  
def taskOne(input_text):
    print('---')
    print(input_text)
    print('---')
    return len(re.findall(r'\b[aeiouAEIOU]+\b', input_text))
  
def taskTwo(paragraph, shift):
    encoded_paragraph = []
    for char in paragraph:
        if 'a' <= char <= 'z':
            # Handle lowercase letters
            new_ord = (ord(char) - ord('a') + shift) % 26 + ord('a')
            encoded_paragraph.append(chr(new_ord))
        elif 'A' <= char <= 'Z':
            # Handle uppercase letters
            new_ord = (ord(char) - ord('A') + shift) % 26 + ord('A')
            encoded_paragraph.append(chr(new_ord))
        else:
            # Keep other characters (spaces, punctuation, numbers) as they are
            encoded_paragraph.append(char)
    return ''.join(encoded_paragraph)
  
def taskThree():
    lines = file_content.splitlines()
    lines.reverse()
    reversed_paragraph = "\n".join(lines)
    print(reversed_paragraph)
    
  
def taskFour():
    pass

if __name__ == "__main__":

    # Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o u)
    print("Number of vowels in the paragraph: ", taskOne(file_content))
    print('---')
    # Task-2 - encode the paragraph by shifting the position of each character by a variable value e.g. I am a boy (1) -> J bn b cpz
    shift_value = 1
    encoded_paragraph = taskTwo(file_content, shift_value)
    print(f"{encoded_paragraph}")
    print('---')
    # Task-3 - Reverse the entire paragraph line by line e.g. I am a boy -> yob a ma I
    print(taskThree)
    # Task-4 - Reverse the order of character of each word e.g. I am a boy -> I ma a yob
