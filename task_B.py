import random
import re

text = './news.txt' 
with open(text,'r') as f:
    paragraph = f.read()
print(paragraph) #檢查內容


def hammer_task_0():
    '''example function'''

    team = ['TC', 'Phoebe', 'Kindrick']
    result = random.sample(team, 1)
    return result
  

# Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o u)  
    # 看段落中 > 每個單字 > 有 a、e、i、o、u > 有幾個
def memberOne():
    # 用正則式更準確擷取「字母組成的單字」（忽略標點）
    words = re.findall(r"[A-Za-z']+", paragraph)
    vowels = set('aeiouAEIOU')  # 用 set 查找
    count = 0 
    for w in words: #逐個單字看
        if any ( ch in vowels for ch in w): #如果這個字 w 中有母音
            count +=1

    print(f'[Task-1] 含母音的單字數：{count}')
  

# Task-2 - encode the paragraph by shifting the position of each character by a variable value e.g. I am a boy (1) -> J bn b cpz
#  將字母往後移一位
def memberTwo(shift=1):
    def shift_char(c):
        if 'a' <= c <= 'z':
            return chr((ord(c)-ord('a')+shift) % 26+ord('a'))
        if 'A' <= c <= 'Z':
            return chr((ord(c) - ord('A') + shift) % 26 + ord('A'))
        return c  # 非英文字母不動
    encoded = ''.join(shift_char(c) for c in paragraph)
    print(f'[Task-2] 位移 {shift} 後的段落：\n{encoded[:200]} ...')  # 只示範前 200 字
    return encoded

  
# Task-3 - Reverse the entire paragraph line by line e.g. I am a boy -> yob a ma I
#  整段反轉
def memberThree():
    lines = paragraph.splitlines()
    reversed_lines = [line[::-1] for line in lines]
    result = '\n'.join(reversed_lines)
    print('[Task-3] 每行反轉完成（僅示範前 2 行）：')
    print('\n'.join(reversed_lines[:2]))
    return result
  
# Task-4 - Reverse the order of character of each word e.g. I am a boy -> I ma a yob
# 單字反轉    
def memberFour():
    words = re.findall(r"\S+|\s+", paragraph)  # 保留空白（\s+）和非空白（\S+）
    rev_words = [w[::-1] if not w.isspace() else w for w in words]
    result = ''.join(rev_words)
    print('[Task-4] 單字內字母反轉完成（示範前 200 字）：')
    print(result[:200], '...')
    return result


if __name__ == "__main__":
    print(hammer_task_0())    
    print('====='*10)
    memberOne() 
    print('====='*10)
    memberTwo() 
    print('====='*10)
    memberThree()
    print('====='*10)
    memberFour() 
    
    

    # Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o u)
    
    # Task-2 - encode the paragraph by shifting the position of each character by a variable value e.g. I am a boy (1) -> J bn b cpz

    # Task-3 - Reverse the entire paragraph line by line e.g. I am a boy -> yob a ma I

    # Task-4 - Reverse the order of character of each word e.g. I am a boy -> I ma a yob
