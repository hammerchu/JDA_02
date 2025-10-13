import random

text = './news.txt'
f = open(text, "r")
print(f.read())


def hammer_task_0():
    '''example function'''

    team = ['hammer', 'billy', 'christina']
    result = random.sample(team, 1)
    return result
  

def vowels(input):
    count = 0
    words = input.split()
    for word in words:
        if any(v in word for v in "aeiouAEIOU"):
            count += 1
    return count
  

def encode(input):
    result = ""
    shift_value = 1
    for char in input:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift_value) % 26 + base)
        else:
            result += char
    return result


def reverse_lines(input):
    lines = input.strip().split("\n")
    reversed_lines = [line[::-1] for line in lines]
    return "\n".join(reversed_lines)

  

def reverse_each_word(input):
    words = input.split()
    reversed_words = [word[::-1] for word in words]
    return ' '.join(reversed_words)



if __name__ == "__main__":
    print(hammer())
    print('Number of words with vowel characters: ',vowels(text))
    print('Encode Paragraph: ',encode(text))
    print('Reversed the paragraph line', reverse_lines(text))
    print('Reverse the order of character of each word:', reverse_each_word(text) )
   
    # Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o u)
    
    # Task-2 - encode the paragraph by shifting the position of each character by a variable value e.g. I am a boy (1) -> J bn b cpz

    # Task-3 - Reverse the entire paragraph line by line e.g. I am a boy -> yob a ma I

    # Task-4 - Reverse the order of character of each word e.g. I am a boy -> I ma a yob
