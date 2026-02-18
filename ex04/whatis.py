import sys

if len(sys.argv) != 2:
  print("AssertionError: more than one argument is provided")
else:
  try:
    num = int(sys.argv[1])
    if num % 2 == 0:
        print("I'm Even.")
    else:
        print("I'm Odd.")
  except ValueError:
    print(Error)
    print("AssertionError: argument is not an integer")