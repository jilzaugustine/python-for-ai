sentence=input("enter the sentence")
words=[]
words=sentence.split()
total_words=len(words)
unique=[]
for item in words:
    if item not in unique:
        unique.append(item)
print(unique)
print(total_words)
longest_word=max(words,key=len)
longest_length=len(longest_word)
print(f"longest word is {longest_word} with length {longest_length}")
        
