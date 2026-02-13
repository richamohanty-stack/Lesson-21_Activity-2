def match_words(words):
    ctrl = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctrl += 1
            lst.append(word)

    print("List of words with the same first and last letter: \n", lst)
    return

count = match_words(['abc', 'cfc', 'xyz', 'aba', '1221'])
print("Number of words with the same first and last letter: \n", count)