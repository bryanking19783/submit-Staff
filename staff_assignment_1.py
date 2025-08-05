# Defining the function with a dictionary item 
def roman_to_int(s: str) -> int:
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
    total = 0

# Iterate from the second-to-last character to handle cases where subtraction is nessecary for translation
    for i in range(len(s) - 1):
        current_value = roman_values[s[i]]
        next_value = roman_values[s[i+1]]
        
        if current_value < next_value:
            total -= current_value
        else:
            total += current_value
            
    # Add the value of the last character
    total += roman_values[s[-1]]
    
    return total

# using try-except block to create an error message upon receiving an innacurate roman numeral
try:
  user_input = input("Place your numeral here: ")
  print(roman_to_int(user_input))
except KeyError as e :
    print(f"this is not a roman numeral")
