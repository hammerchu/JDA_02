import random

text = './news.txt'
f = open(text, "r")
print(f.read())


def hammer_task_0():
    '''example function'''

    team = ['hammer', 'billy', 'christina']
    result = random.sample(team, 1)
    return result
  
# Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o u)
def memberOne():
    with open(text, "r") as f:
        paragraph = f.read().lower()
    words = paragraph.split()
    vowels = set('aeiou')
    count = sum(1 for word in words if any(char in vowels for char in word))
    print(f"Task 1 - Total words with vowels: {count}")
    return count

# Task-2 - encode the paragraph by shifting the position of each character by a variable value e.g. I am a boy (1) -> J bn b cpz
def memberTwo():
    

# Task-3 - Reverse the entire paragraph line by line e.g. I am a boy -> yob a ma I
def memberThree():
    

# Task-4 - Reverse the order of character of each word e.g. I am a boy -> I ma a yob
def memberFour():
    


if __name__ == "__main__":
    print(hammer())
    print('call memberOne() ')
    print('call memberTwo() ')
    print('call memberThree() ')
    print('call memberFour() ')
   
    
    
    

    

    
