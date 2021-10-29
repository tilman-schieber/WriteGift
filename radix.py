from string import ascii_uppercase,digits
#from functools import partial

def nary (i:int,radix:int)->str:
    symbols=digits+ascii_uppercase
    if i == 0:
        return '0'
    nums = []
    while i:
        i, r = divmod(i, radix)
        nums.append(symbols[r])
    return ''.join(reversed(nums))
    

def explain(s:str, radix:int)->str:
  for i 

def width (s:str,w:int)->str:
  if len(s)>w:
    return s[-w:]
  else:
    return s.rjust(w,'0')



