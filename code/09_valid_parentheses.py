u_input = "{[]}"
# Initialize bracket list
l_bracket = []

is_valid = True

pairs = {
    ")": "(",
    "]": "[",
    "}": "{"
}


for bracket in u_input:
    if bracket in "{([":
            l_bracket.append(bracket)
    elif bracket in "}])":
           if len(l_bracket) != 0:
                 if l_bracket[-1] == pairs[bracket]:
                       l_bracket.pop()
                 else:
                       is_valid = False
           else:
                 is_valid = False
if len(l_bracket) == 0 and is_valid:
      print("valid")
else:
      print("Invalid")
            
                 
                 
                 
