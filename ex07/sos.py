import sys

def main():
  """
  Converts a string to Morse code using the MORSE_CODE_DICT.
  """
  if len(sys.argv) != 2:
    raise ValueError(" the arguments are bad")
  NESTED_MORSE = {
    'A': '.-',
    'B': '-...',
    'C': '-.-.',
    'D': '-..',
    'E': '.',
    'F': '..-.',
    'G': '--.',
    'H': '....',
    'I': '..',
    'J': '.---',
    'K': '-.-',
    'L': '.-..',
    'M': '--',
    'N': '-.',
    'O': '---',
    'P': '.--.',
    'Q': '--.-',
    'R': '.-.',
    'S': '...',
    'T': '-',
    'U': '..-',
    'V': '...-',
    'W': '.--',
    'X': '-..-',
    'Y': '-.--',
    'Z': '--..',
    '1': '.----',
    '2': '..--',
    '3': '...--',
    '4': '....-',
    '5': '.....',
    '6': '-....',
    '7': '--...',
    '8': '---..',
    '9': '----.',
    '0': '-----',
    ',': '--..--',
    '.': '.-.-.-',
    '?': '..--..',
    '/': '-..-.',
    '-': '-....-',
    '(': '-.--.',
    ')': '-.--.-'
  }
  s = sys.argv[1]
  output = ""
  for char in s:
    if char.upper() in NESTED_MORSE:
      output += NESTED_MORSE[char.upper()]
    else :
      raise ValueError(" the arguments are bad")
  print(output)

if __name__ == "__main__":
    
    try:
        main()
    except Exception as e:
        print(f"AssertionError: {e}")