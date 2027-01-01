"""
Codewars: Title Case (6 kyu)

DESCRIPTION:

Write a function that converts a string into title case.

A string is in title case when:
1. The first letter of every word is capitalised.
2. The remaining letters of each word are lowercase.
3. Certain minor words (exceptions) remain lowercase, unless they are the first word.

The function accepts two arguments:
- title: The original string to convert.
- minor_words: An optional, space-separated string containing words that should remain lowercase.

Requirements:
- The first word must always be capitalised, even if it appears in minor_words.
- All other words found in minor_words must remain lowercase.
- Minor-word matching must be case-insensitive.
- The original casing of both arguments should not affect the result.

Examples:

title_case('a clash of KINGS', 'a an the of')
# Expected: 'A Clash of Kings'

title_case('THE WIND IN THE WILLOWS', 'The In')
# Expected: 'The Wind in the Willows'

title_case('the quick brown fox')
# Expected: 'The Quick Brown Fox'
"""



def title_case(title, minor_words=''):
    minor_words = minor_words.lower().split()
    words = title.lower().split()

    result = []

    for i, word in enumerate(words):
        if i == 0:
            result.append(word.capitalize())
        elif word in minor_words:
            result.append(word)
        else:
            result.append(word.capitalize())

    return " ".join(result)