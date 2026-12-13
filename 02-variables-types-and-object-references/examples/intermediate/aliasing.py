from copy import copy, deepcopy

source = [[1], [2]]
alias = source
shallow = copy(source)
deep = deepcopy(source)
source[0].append(99)
print(alias)    # same outer object
print(shallow)  # nested list is shared
print(deep)     # nested list was copied