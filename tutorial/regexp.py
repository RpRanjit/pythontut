import re

# character
# print(re.findall(r'[Gg]eeks', 'GeeksforGeeks: \ A computer science portal for geeks.'))

# range
# print('Range', re.search(r'[a-zA-Z]', 'x'))

# negation
# print(re.search(r'[^a-z]', 'c'))
print(re.search(r'G[e]', 'Geeks'))