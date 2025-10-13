import random

text = './news.txt'
f = open(text, "r")
print(f.read())


def hammer_task_0():
    '''example function'''

    team = ['hammer', 'billy', 'christina']
    result = random.sample(team, 1)
    return result
  
def memberOne():
    with open('./news.txt', "r", encoding="utf-8") as f: 
        content = f.read()
    
    words = content.split()
    vowels = 'aeiouAEIOU'  
    
    count = 0
    for word in words:
        has_vowel = False  
        
        for letter in word:
            if letter in vowels:
                has_vowel = True
        
        if has_vowel:
            count += 1
    
    return count
print(memberOne())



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
