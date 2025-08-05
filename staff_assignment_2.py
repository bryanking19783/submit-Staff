def checkValid(s: str) -> bool:
    st = [] 
    for i in s:
        if i == '(' or i == '{' or i == '[': # when we get an opening bracket we push it into a stack
            st.append(i) 
        else: 
            if len(st) == 0:
                return False
            ch = st[-1]
            st.pop()
            if (i == ')' and ch == '(') or (i == ']' and ch == '[') or (i == '}' and ch == '{'):
                continue
            else:
                return False
            
    return len(st) == 0

# This python fuction "checkValid" takes the parameter "s" and that is the string that would be evaluated based on Validity

# st is stack and it's a python list that emulates the stack 

if __name__ == '__main__':
    user_input = input("place parenthesies here: " )
    s = user_input 
    if checkValid(s):
        print("True")
    else:
        print("False")

    original_string = user_input
    limit = 10 # This sets a limit on the amount of characters in a string
    if len(original_string) > limit:
        print(f"String is too long. Maximum allowed length is {limit}, but got {len(user_input)}.") 
    # This prints an error when the limit is surpassed

        
    

# When the function examines all the characters in the string, it will check if the stack is empty.

# If the stack is empty that means the stack is valid and will print "true"
 
# If the stack isnt empty it means the stack isnt valid and prints false. 

