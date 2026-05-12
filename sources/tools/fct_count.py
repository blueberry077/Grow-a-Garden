#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden | Tools
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE fct_count.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-02-03
DESCRIPTION
  Programme qui compte le nombre de fonctions Python
  dans un dossier.

"""

import os
import sys

def main():
  """
  Fonction principale
  
  Args:
  
  Returns:
    NoneType
  """
  print("FUNCTION COUNTER Grow-a-Garden Tools v1.0")
  if len(sys.argv) < 2:
    print("error: pas assez d'arguments")
    print(f"usage: python {sys.argv[0]} dossier")
    return
  
  liste_fichiers = []
  # https://stackoverflow.com/questions/3207219/how-do-i-list-all-files-of-a-directory
  for (dirpath, dirnames, filenames) in os.walk(sys.argv[1]):
      liste_fichiers.extend(filenames)
      break

  count = 0
  documented_count = 0
  check_next_line = True
  for file in liste_fichiers:
    filename = os.sep.join([sys.argv[1], file])
    with open(filename, "r") as finp:
      infile_count = 0
      infile_doc_count = 0
      for line in finp:
        line = line.strip()
        if check_next_line:
          if line.startswith("\"\"\"") or line.startswith("\'\'\'"):
            documented_count += 1
            infile_doc_count += 1
          check_next_line = False
        if line.startswith("def "):
          count += 1
          infile_count += 1
          check_next_line = True
      print(f"{filename} contient {infile_count} fonctions avec {infile_doc_count} documentées.")

  print(f"{sys.argv[1]} contient {count} fonctions")
  print(f"dont {count-documented_count} non-documentées")

main()