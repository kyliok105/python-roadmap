from task46 import extract_words, count_words, top_words

print(extract_words("Привет, мир! Привет."))
print(extract_words("Hello   World"))
print(extract_words(""))
print(extract_words("123 !!!"))
print(extract_words("Кот-пёс"))
print(extract_words("It's"))
print(extract_words("ДА да Да"))
print(extract_words("a1b"))
print(count_words(['b','a','b','c','a','b']))
print(count_words([]))
print(top_words({'b':3,'a':2,'c':1}, 2))
print(top_words({'b':3,'a':2,'c':1}, 10))
print(top_words({'b':1,'a':1}, 2))
print(top_words({}, 3))
print(top_words({'a':1}, 0))
print(top_words({'a':1}, -2))

