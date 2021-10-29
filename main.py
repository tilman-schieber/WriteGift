##
##  Generiert MC-Fragen zu Zahlumrechnungen im Moodle GIFT-Format
##  Die Ausgabe (direkt in Moodle importierbar) ist in binary.gift
##

from string import Template
from random import seed,sample,randint
from sampler import biased_sample
from radix import nary,width

binary8bit = lambda i : width(nary(i,2),8)




############################################################
#### bin2dec: Umwandeln von Binär in Dezimalzahlen
############################################################

# generiert eine Erklärung zu einer Binärzahl der Form "2^2 + 2^1 = 4 + 2 = 6"
def explain_binary(n):
  bin_str='{:b}'.format(n)
  s1=''
  s2=''
  msb=len(bin_str)
  for i in range(msb,0,-1):
    if bin_str[msb-i]=='1':
      s1+=f'2<sup>{i-1}</sup>^ + '
      s2+=str(2**(i-1))+' + '
  ret=s1.rstrip(' +')
  if len(s2)>6:
    ret+=' = '
    ret+=s2.rstrip(' +')
  ret+=' = '+str(n)
  ret=ret.replace('=','\=')
  return ret

# Ausgabedatei öffnen
with open("gift/bin2dec.gift", "w") as out:
  seed()
  tbin2dec=Template("""::$bin in $t umwandeln::
  [markdown]Die Binärzahl **$bin** entspricht der Dezimalzahl{
  =$t #$t_exp
  ~$f1 #$f_exp
  ~$f2 #$f_exp
  ~$f3 #$f_exp
  }""")

  # Zahlenraum aus dem Aufgaben generiert werden
  pop = list(range(1,32))+[64,128,255]

  # Hilfsfunktion: stellt Dezimalzahl als 8bit Binärstring dar
  bin_str = lambda n:'{0:08b}'.format(n)

  # Generiere 20 Aufgaben
  for t in sample(pop,20):
    f=biased_sample(pop,3,t)
    exp=explain_binary(t)
    out.write(tbin2dec.substitute(bin=bin_str(t), t=t, f1=f[0], f2=f[1], f3=f[2], t_exp='Richtig! denn '+exp, f_exp='Nein, rechne '+exp))
    out.write('\n\n')

############################################################
#### dec2bin: Umwandeln von Dezimal in Binärzahlen
############################################################
with open("gift/dec2bin.gift", "w") as out:
  tdec2bin=Template("""::$dec in $t umwandeln::
  [markdown]Die Zahl **$dec** ist als Binärzahl{
  =$t #$t_exp
  ~$f1 #$f_exp
  ~$f2 #$f_exp
  ~$f3 #$f_exp
  }""")
  # Zahlenraum aus dem Aufgaben generiert werden
  pop = list(range(1,32))+[64,128,255]
  # Generiere 20 Aufgaben    
  for t in sample(pop,20):
    f=biased_sample(pop,3,t)
    exp=explain_binary(t)
    f=list(map(bin_str,f))
    out.write(tdec2bin.substitute(dec=t, t=bin_str(t), f1=f[0], f2=f[1], f3=f[2], t_exp='Richtig! denn '+exp, f_exp=f'Schreibe {t} als Summe von Zweierpotenzen:'+exp))
    out.write('\n\n')

############################################################
#### hex2bin: Umwandeln von Hexadezimal in Binärzahlen
############################################################

with open("gift/hex2bin.gift", "w") as out:
  thex2bin=Template("""::$hex in $t umwandeln::
  [markdown]Die Hexadezimalzahl **$hex** ist als Binärzahl{
  =$t
  ~$f1
  ~$f2
  ~$f3
  }""")
  # Zahlenraum aus dem Aufgaben generiert werden
  pop = range(1,2**16)
  # stellt Dezimalzahl als Hexadezimalzahl dar
  hex_str = lambda n:'{:x}'.format(n)
  # Gibt Binärzahl in 4er-Gruppen aus: 0010 1000 0101 1000
  def bin_str4(n,width=16):
    bin_str = ('{0:0'+str(width)+'b}').format(n)
    ret=''
    while bin_str:
      if ret:
        ret=' '+ret
      ret=bin_str[-4:]+ret
      bin_str = bin_str[:-4]
    return ret
  
  # Generiere 20 Aufgaben    
  for t in sample(pop,20):
    hamming_distance = lambda a,b : bin(a^b).count("1")
    f=biased_sample(pop,3,t,hamming_distance)
    f=list(map(bin_str4, f))
    out.write(thex2bin.substitute(hex=hex_str(t), t=bin_str4(t), f1=f[0], f2=f[1], f3=f[2]))
    out.write('\n\n')

############################################################
#### binaddition: Addition zweier Binärzahlen
############################################################

with open("gift/binaddition.gift", "w") as out:
  tbinadd=Template("""::$a + $b \= $t::
  [html]Addiere die zwei Binärzahlen <samp>$a</samp> und <samp>$b</samp><br>
  schreibe das Ergebnis als 8-bit Binärzahl (z.B. <samp>00100100</samp>) 
  <pre>$a
  $b</pre>
  {=$t}""")

  # Zahlenraum aus dem Aufgaben generiert werden
  pop = range(64,256)
  # Generiere 40 Aufgaben    
  for t in sample(pop,40):
    # wir sind erst glücklich wenn bei der Addition ein Übertrag auftritt
    happy=False
    while not happy:
      a=randint(1,t)
      b=t-a
      # Wenn sich bitweises Oder und Addition unterscheiden, tritt ein Übertrag auf.
      happy=(a+b)!=(a|b)
      
    out.write(tbinadd.substitute(t=bin_str(t), a=bin_str(a), b=bin_str(b)))
    out.write('\n\n')

############################################################
#### complement: negative Zahlen als Zweierkomplement
############################################################

with open("gift/complement.gift", "w") as out:
  tcomplement=Template("""::$neg im Zweierkomplement als $t darstellen::
  [markdown]Wie stellt man die negative Zahl **$neg** im 8-bit Zweierkomplement dar?{
  =$t #$t_exp
  ~$f1 #$f_exp
  ~$f2 #$f_exp
  ~$f3 #$f_exp
  }""")
  # Zahlenraum aus dem Aufgaben generiert werden
  pop = range(-128,0)
  # Generiere 20 Aufgaben    
  for neg in sample(pop,20):
    t=256+neg
    f=biased_sample(pop,3,neg)
    f=list(map(bin_str,f))

    exp=f'Die positive Binärzahl {-neg} stellt man als {bin_str(-neg)} dar. Das Zweierkomplement davon ist {bin_str(t)}'
    out.write(tcomplement.substitute(neg=neg, t=bin_str(t), f1=f[0], f2=f[1], f3=f[2], t_exp='Ja. '+exp, f_exp='Falsch: '+exp))
    out.write('\n\n')

###########################################################
#### multibase: Verschiedene Zahlensysteme
############################################################

with open("gift/multibase.gift", "w") as out:
  tmultibase=Template("""::$neg im Zweierkomplement als $t darstellen::
  [markdown]Wie stellt man die negative Zahl **$neg** im 8-bit Zweierkomplement dar?{
  =$t  
  ~$f1 
  ~$f2 
  ~$f3 
  }""")

  tf = lambda b: '=' if b else '~'