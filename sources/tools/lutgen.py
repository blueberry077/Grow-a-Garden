#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden | Tools
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE lutgen.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-02-24
DESCRIPTION
  Programme qui génère une LUT à partir d'une fonction

"""

START         = 0
END           = 1
ENTRIES_COUNT = 100

def smoothstep_11(t):
  """
  Fonction smoothstep de degré 11.
  
  Args:
    t (float) : valeur d'interpolation entre 0 et 1
  
  Returns:
    float : valeur interpolée
  """
  x = 462*t**6 - 1980*t**7 + 3465*t**8 - 3080*t**9 + 1386*t**10 - 252*t**11
  return x

res = []
def main():
  """
  Fonction principale.
  
  Args:
  
  Returns:
    NoneType
  """
  x = START
  step = (END - START) / ENTRIES_COUNT
  while x < END + step:
    res.append(smoothstep_11(x))
    x += step
  print(res)

main()