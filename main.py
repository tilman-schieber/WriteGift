##
##  Generiert MC-Fragen zu Zahlumrechnungen im Moodle GIFT-Format
##  Die Ausgabe (direkt in Moodle importierbar) ist im verzeichnis gift/
##

from string import Template
from random import seed,sample,randint,random,choices,choice
from sampler import biased_sample,triangular_sample
from radix import nary,width,explain

binary8bit = lambda i : width(nary(i,2),8)
# Hilfsfunktion: stellt Dezimalzahl als 8bit Binärstring dar
bin_str = lambda n:'{0:08b}'.format(n)


def bin2dec(count=50):
  ############################################################
  #### bin2dec: Umwandeln von Binär in Dezimalzahlen
  ############################################################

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
    pop = list(range(1,64))+[128,255]

    # Generiere 20 Aufgaben
    for t in sample(pop,count):
      f=biased_sample(pop,3,t)
      #f=triangular_sample(pop,3,t,remove_center=True, log_spread=True)
      exp="$$"+explain(t,2)+f' \= {t}$$'
      out.write(tbin2dec.substitute(bin=bin_str(t), t=t, f1=f[0], f2=f[1], f3=f[2], t_exp='Richtig! denn '+exp, f_exp='Nein, rechne '+exp))
      out.write('\n\n')

def dec2bin(count=50):
  ############################################################
  #### dec2bin: Umwandeln von Dezimal in Binärzahlen
  ############################################################
  with open("gift/dec2bin.gift", "w") as out:
    tdec2bin=Template("""::$dec in $t umwandeln::
    [markdown]Die Zahl **$dec** ist als Binärzahl{
    =$t
    #$t_exp
    ~$f1
    #$f_exp
    ~$f2
    #$f_exp
    ~$f3
    #$f_exp
    }""")
    # Zahlenraum aus dem Aufgaben generiert werden
    pop = list(range(1,64))+[128,255]
    # Generiere count Aufgaben    
    for t in sample(pop,count):
      f=biased_sample(pop,3,t)
      #f=triangular_sample(pop,3,t,remove_center=True, log_spread=True)
      exp="$$"+explain(t,2)+f' \= {t}$$'
      f=list(map(bin_str,f))
      out.write(tdec2bin.substitute(dec=t, t=bin_str(t), f1=f[0], f2=f[1], f3=f[2], t_exp='Richtig! denn '+exp, f_exp=f'Schreibe {t} als Summe von Zweierpotenzen:'+exp))
      out.write('\n\n')

def hex2bin(count=50):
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
    for t in sample(pop,count):
      hamming_distance = lambda a,b : bin(a^b).count("1")
      f=biased_sample(pop,3,t,hamming_distance)
      f=list(map(bin_str4, f))
      out.write(thex2bin.substitute(hex=hex_str(t), t=bin_str4(t), f1=f[0], f2=f[1], f3=f[2]))
      out.write('\n\n')

def binaddition(count=30):
############################################################
#### binaddition: Addition zweier Binärzahlen
############################################################

  with open("gift/binaddition.gift", "w") as out:
    tbinadd=Template("""::$a + $b \= $t::
    [html]Addiere die zwei Binärzahlen <samp>$a</samp> und <samp>$b</samp><br>
    schreibe das Ergebnis als 8-bit Binärzahl (z.B. <samp>00100100</samp>) 
    <pre>$a
    $b</pre>
    {=$t}\n\n""")

    # Zahlenraum aus dem Aufgaben generiert werden
    pop = range(64,256)
    # Generiere 'count' Aufgaben    
    for t in sample(pop,count):
      # wir sind erst glücklich wenn bei der Addition ein Übertrag auftritt
      happy=False
      while not happy:
        a=randint(1,t)
        b=t-a
        # Wenn sich bitweises Oder und Addition unterscheiden, tritt ein Übertrag auf.
        happy=(a+b)!=(a|b)
        
      out.write(tbinadd.substitute(t=bin_str(t), a=bin_str(a), b=bin_str(b)))


def complement(count=50):
  ############################################################
  #### complement: negative Zahlen als Zweierkomplement
  ############################################################

  with open("gift/complement.gift", "w") as out:
    tcomplement=Template("""::$neg im Zweierkomplement als $t darstellen::
    [markdown]Wie stellt man die negative Zahl **$neg** im 8-bit Zweierkomplement dar?{
    =$t 
    #$t_exp
    ~$f1 
    #$f_exp
    ~$f2 
    #$f_exp
    ~$f3 
    #$f_exp
    }\n\n""")
    # Zahlenraum aus dem Aufgaben generiert werden
    pop = range(-128,0)
    # Generiere 20 Aufgaben    
    for neg in sample(pop,20):
      t=256+neg
      f=biased_sample(pop,3,neg)
      f=list(map(bin_str,[256+x for x in f]))

      exp=f'Die positive Binärzahl {-neg} stellt man als {bin_str(-neg)} dar. Das Zweierkomplement davon ist {bin_str(t)}'
      out.write(tcomplement.substitute(neg=neg, t=bin_str(t), f1=f[0], f2=f[1], f3=f[2], t_exp='Ja. '+exp, f_exp='Falsch: '+exp))



def multibase(count=50):
  ###########################################################
  #### multibase: Verschiedene Zahlensysteme
  ############################################################

  with open("gift/multibase.gift", "w") as out:
    tmultibase=Template("""::$q umwandeln::
    [html]Die Zahl $q entspricht der Zahl...
    {
    =$t
    #$texp
    ~$f0 
    #$f0exp
    ~$f1 
    #$f1exp
    ~$f2 
    #$f2exp
    }\n\n""")
    common_bases = {2:"binär", 8:"oktal",10:"dezimal", 16:"hexadezimal"}
    rare_bases=[3,4,5,6,7,9]
    base_name = lambda b : common_bases[b]+f' (Basis {b})' if b in common_bases else f'mit Basis {b}' 
    def format_number(n,radix):
      return f'{nary(n,radix)} {base_name(radix)}'
    
    pop=range(8,64)
    for n in triangular_sample(pop,count,18):
      local_common_bases=common_bases.copy()
      question_base = choices([10,2,16,8],weights=[50,20,20,10])[0]
      del local_common_bases[question_base]      
      number_bases=list()
      for _ in range(0, 5):
        base = choice(list(local_common_bases.keys())) if random()<0.8 else choice(rare_bases)
        number_bases.append(base)
      question_number = format_number(n,question_base)
      false_numbers=triangular_sample(pop,3,n,remove_center=True, log_spread=True)
      
      explain_question='' if question_base==10 else explain(n,question_base)+f'\= {n} und <br>'
      true_base=number_bases[-1]
      true_answer=format_number(n,true_base)
      texp=f"Richtig! Denn {explain_question+'$$'+explain(n,true_base)} \= {n}$$"
      false_answers=list()
      fexp=list()
      for n,b in zip(false_numbers,number_bases):
        false_answers.append(format_number(n,b))
        fexp.append(f"Falsch, denn {explain_question+explain(n,b)} \= {n}")
      values={'q'   :question_number,
              't'   :true_answer,
              'f0'  :false_answers[0],
              'f1'  :false_answers[1],
              'f2'  :false_answers[2],
              'texp':texp,
              'f0exp':fexp[0],
              'f1exp':fexp[1],
              'f2exp':fexp[2]}
      out.write(tmultibase.substitute(**values))

bin2dec(40)
multibase(40)
hex2bin(40)
#binaddition(40)
complement(40)
dec2bin(40)
