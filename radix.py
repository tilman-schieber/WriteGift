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
    

def explain(i:int, radix:int, multiply=False, superscript_begin='^', superscript_end='')->str:
  coeff = lambda c : '' if c in {'0','1'} else c+'\u00B7'
  polynom1 = lambda p : f"{coeff(p[1])}{radix}{superscript_begin}{p[0]}{superscript_end}"
  polynom2 = lambda p : f"{coeff(p[1])}{radix**p[0]}"
  l = list(enumerate(reversed(nary(i,radix))))
  l = filter(lambda p:p[1]!='0',l)
  l = map(polynom2 if multiply else polynom1,l)
  return ' + '.join(l)

def width (s:str,w:int)->str:
  if len(s)>w:
    return s[-w:]
  else:
    return s.rjust(w,'0')




