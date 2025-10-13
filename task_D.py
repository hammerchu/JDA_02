import random

text = './news.txt'
f = open(text, "r",encoding="utf-8")
file_context = f.read()
print(file_context)


def hammer_task_0():
    '''example function'''

    team = ['hammer', 'billy', 'christina']
    result = random.sample(team, 1)
    return result
  
def memberOne():
    pass
  
def memberTwo():
    pass
  
def memberThree():
    lines = file_context.splitlines()  # Split the text into a list of lines
    reversed_lines = [line[::-1] for line in lines]  # Reverse each line
    reversed_text = "\n".join(reversed_lines)  # Join the reversed lines back
    return reversed_text
def memberFour():
    pass


if __name__ == "__main__":
    print(hammer_task_0())
    print('call memberOne() ')
    print('call memberTwo() ')
    print('call memberThree() ')
    print(memberThree())
    print('call memberFour() ')
   
    # Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o u)
    
    # Task-2 - encode the paragraph by shifting the position of each character by a variable value e.g. I am a boy (1) -> J bn b cpz

    # Task-3 - Reverse the entire paragraph line by line e.g. I am a boy -> yob a ma I

    # Task-4 - Reverse the order of character of each word e.g. I am a boy -> I ma a yob
