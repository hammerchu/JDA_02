import random
import re


text = './news.txt'
f = open(text, "r")
file_content = f.read()
print(file_content)


def hammer_task_0():
    '''example function'''

    team = ['hammer', 'billy', 'christina']
    result = random.sample(team, 1)
    return result

def hammer_task_1(input_text):
    '''Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o u)'''
    print('---')
    print(input_text)
    print('---')
    return len(re.findall(r'\b[aeiouAEIOU]+\b', input_text))
  
def memberOne():
    pass
  
def memberTwo():
    pass
  
def memberThree():
    pass
  
def memberFour():
    pass


if __name__ == "__main__":

    print('Number of words with vowel characters: ',hammer_task_1(file_content)) # test for task-1
   
    # Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o u)
    
def count_words_with_vowels(paragraph):
    vowels = set("aeiouAEIOU")
    words = paragraph.split()
    count = 0
    for word in words:
        if any(char in vowels for char in word):
            count += 1
    return count

paragraph = "This is an example paragraph to test how many words contain vowels."
result = count_words_with_vowels(paragraph)
print("Total words with vowels:", result)

    
    # Task-2 - encode the paragraph by shifting the position of each character by a variable value e.g. I am a boy (1) -> J bn b cpz

    # Task-3 - Reverse the entire paragraph line by line e.g. I am a boy -> yob a ma I

    # Task-4 - Reverse the order of character of each word e.g. I am a boy -> I ma a yob
