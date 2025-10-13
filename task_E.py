import random

text = './news.txt'
f = open(text, "r", encoding ="utf-8")
print(f.read())
file_content =f.read()


def hammer_task_0():
    '''example function'''

    team = ['hammer', 'billy', 'christina']
    result = random.sample(team, 1)
    return result
  
def memberOne():
    
    print('---')
    print(file_content)
    print('---')
    return len(re.findall(r'\b[aeiouAEIOU]+\b', file_content))



  
def memberTwo(text, shift):
    encoded = ''
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            # Shift character and wrap around alphabet
            encoded += chr((ord(char) - base + shift) % 26 + base)
        else:
            # Keep spaces and punctuation unchanged
            encoded += char
    return encoded

# Example usage
paragraph = "I am a boy"
shift_value = 1

encoded_text = encode_paragraph(paragraph, shift_value)
print("Encoded:", encoded_text)

  

def reverse_lines(paragraph):
    lines = paragraph.strip().split('\n')
    reversed_lines = []
    for line in lines:
        reversed_line = ' '.join(word[::-1] for word in line.split()[::-1])
        reversed_lines.append(reversed_line)
    return '\n'.join(reversed_lines)


  
def memberFour():
    pass


if __name__ == "__main__":
    #print(hammer())
    print('call memberOne() ')
    print('call memberTwo() ')
    print('call memberThree() ')
    print('call memberFour() ')
   
    # Task-1 - count the total number of words in the paragraph that contains vowel characters(a, e, i, o u)
    
    # Task-2 - encode the paragraph by shifting the position of each character by a variable value e.g. I am a boy (1) -> J bn b cpz

    # Task-3 - Reverse the entire paragraph line by line e.g. I am a boy -> yob a ma I

    # Task-4 - Reverse the order of character of each word e.g. I am a boy -> I ma a yob
