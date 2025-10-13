import random

text = './news.txt'
with open(text, "r") as f:
    content = f.read()
print(f'The original content:\n{content}')

def michael_task_1(content):
    '''Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o, u)'''
    vowel = 'aeiou'
    count = 0
    length = len(content)
    for i in range(length):
        if content[i].lower() in vowel:
            count += 1
        else:
            pass
    print(f'For Task 1,\nthere are {count} words in the paragraph that contain vowel character.\n')

def michael_task_2(content):
    '''
    Task-2 - encode the paragraph by shifting the position of each character by a variable value
    e.g. I am a boy (1) -> J bn b cpz'''

    shift = 1  # Variable shift value
    encoded = ""
    for char in content:
        if char.isalpha():  # Only shift alphabetic characters
            shifted_char = chr(ord(char) + shift)
        else:
            shifted_char = char  # Keep spaces and punctuation unchanged
        encoded += shifted_char

    print(f'For Task 2, the encoded content:\n{encoded}')

def michael_task_3(content):
    ...

def michael_task_4(content):
    ...

def memberOne():
    pass
  
def memberTwo():
    pass
  
def memberThree():
    pass
  
def memberFour():
    pass


if __name__ == "__main__":
    print(hammer())
    print('call memberOne() ')
    print('call memberTwo() ')
    print('call memberThree() ')
    print('call memberFour() ')
   
    # Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o u)
    
    # Task-2 - encode the paragraph by shifting the position of each character by a variable value e.g. I am a boy (1) -> J bn b cpz

    # Task-3 - Reverse the entire paragraph line by line e.g. I am a boy -> yob a ma I

    # Task-4 - Reverse the order of character of each word e.g. I am a boy -> I ma a yob
