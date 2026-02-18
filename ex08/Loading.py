import os

# So let’s create a function called ft_tqdm.
#The function must copy the function tqdm with the yield operator.

def ft_tqdm(lst: range) -> None:
    """
    A generator function that mimics the behavior of tqdm by yielding each item in the input list.
    
    Args:
        lst (range): A range object representing the list of items to iterate over.
    Yields:
        The current item from the input list.
    """
    total = len(lst)
    for i, item in enumerate(lst):
        print(f"Progress: {i + 1}/{total} ({(i + 1) / total * 100:.2f}%)", end='\r')
        yield item
    print()  # Move to the next line after completion
  
