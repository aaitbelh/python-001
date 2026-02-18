import sys
import string

def main():
    """
    Analyzes a string and counts uppercase, lowercase, punctuation, 
    spaces, and digits.
    """
    
    if len(sys.argv) == 1:
        print("What is the text to count?")
        text = sys.stdin.read()
    else:
      text = "".join(sys.argv[1:])
    upper_count = 0
    lower_count = 0
    punctuation_count = 0
    space_count = 0
    digit_count = 0
    
    for char in text:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1
        elif char in string.punctuation:
            punctuation_count += 1
        elif char.isspace():
            space_count += 1
        elif char.isdigit():
            digit_count += 1
    
    total_chars = len(text)
    print(f"The text contains {total_chars} characters:")
    print(f"{upper_count} upper letters")
    print(f"{lower_count} lower letters")
    print(f"{punctuation_count} punctuation marks")
    print(f"{space_count} spaces")
    print(f"{digit_count} digits")
if __name__ == "__main__":
    main()