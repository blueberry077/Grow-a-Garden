#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE save.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-03-17
DESCRIPTION
  Système de sauvegarde

"""

import globals
import fault
import util

def load(filepath):
  """
  Charge les données du jeu depuis un fichier de sauvegarde
  vers la variable d'état global.
  
  Args:
    filepath (str) : chemin du fichier sauvegarde
  
  Returns:
    int : -1 = erreur
           0 = tout s'est bien passé
  """
  if not util.file_exists(filepath):
    error_msg = \
      "Impossible de lire le fichier sauvegarde.\n" + \
      "Il est peut-être corrompu.\n" + \
      "Le jeu va continuer sans charger la sauvegarde"
    fault.report(error_msg, globals.MSG_LEVEL_WARNING, -1)
    return -1
    
  file = open(filepath, mode="rb")
  content = util.decompress(file.read())
  lines = content.split("\n")
  file.close()
  
  if len(lines) != 5:
    error_msg = \
      "Erreur dans le formattage du fichier sauvegarde.\n" + \
      "Il est peut-être corrompu.\n" + \
      "Le jeu va continuer sans charger la sauvegarde"
    fault.report(error_msg, globals.MSG_LEVEL_WARNING, -1)
    return -1
    
  exec("globals.gameState[\"date\"] = " + lines[0])
  exec("globals.gameState[\"weather\"] = " + lines[1])
  exec("globals.gameState[\"player\"] = " + lines[2])
  exec("globals.gameState[\"garden\"] = " + lines[3])
  return 0

def save(filepath):
  """
  Stocke les données de jeu depuis la variable d'état global
  vers un fichier de sauvegarde.
  
  Args:
    filepath (str) : chemin du fichier de sauvegarde
  
  Returns:
    NoneType
  """
  output = ""
  output += str(globals.gameState["date"]) + "\n"
  output += str(globals.gameState["weather"]) + "\n"
  output += str(globals.gameState["player"]) + "\n"
  output += str(globals.gameState["garden"]) + "\n"
  output = util.compress(output)
  
  file = open(filepath, mode="wb")
  file.write(output)
  file.close()