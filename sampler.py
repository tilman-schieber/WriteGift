from random import sample,triangular
from functools import partial
from math import log2

def triangular_sample(seq,n,center,remove_center=False, log_spread=False):
  # convert sequence to list
  lst=list(seq)
  # find the position of the center to use as the bias of the triangular distribution 
  bias=lst.index(center)
  # exclude the center from being returned
  if remove_center: lst.remove(center)
  # how far can be deviate from the center
  spread = round(len(lst)/log2(len(lst)))
  max = bias+spread if (bias+spread<len(lst)) and log_spread else len(lst)-1
  min = bias-spread if (bias-spread>0) and log_spread else 0
  sample=list()
  for _ in range(0,n):
    random_index = round(triangular(min,max,bias))
    sample.append(lst.pop(random_index))
    max-=1
  return sample


def biased_sample(pop,n,c,metric=lambda a,b:abs(a-b)):
  #biased_sample(range(1,10),5,5)
  """
  generiert eine gewichtete Stichprobe, so dass die Werte nahe um einen Wert c liegen, diesen aber nicht enthalten. Wird verwendet um für MC-Aufgaben falsche Antworten um einen richtigen Wert herum zu generieren.

  Args:
    pop: Liste mit Zahlen aus der die Stichprobe gezogen wird
    n: Größe der Stichprobe
    c: Zentrum der Stichprobe (aber nicht in ihr enthalten)
    metric: optional; funktion mit zwei parametern zur Distanzberechnung. Vorgegeben ist die Betragsmetrik.
     
  Returns:
    Liste mit Stichprobe
  """ 
  PSS_DIVISOR=2
  ret=list()
  # Interpretiere parameter als Liste (praktisch für ranges)
  pop=list(pop)
  # Entferne das Zentrum c
  pop.remove(c)
  # presample size. 
  pss=len(pop)//PSS_DIVISOR
  if pss<n: raise ValueError(f"Maximale Stichprobengröße für Listen der Länge {len(pop)+1} ist {pss}")
  # generiere eine stichprobe ps mit pss werten.
  ps=sample(pop,pss)
  # nimm die drei falschen antworten die der richtigen am nächsten liegen
  for i in range(0,n):
    # generiere die falsche antwort fn:
    fn=min(ps, key=partial(metric,c))
    # entferne sie aus den möglichen falschen Antworten und füge sie der liste ausgewählter falscher Antworten hinzu
    ps.remove(fn)
    ret.append(fn)
  return ret
