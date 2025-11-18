def reverse_words(sentence):
    words = sentence.split()
    reversed_words = words[::-1]
    return " ".join(reversed_words)
sentence = "hello world python" 
result = reverse_words(sentence)
print(result)