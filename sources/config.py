#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE config.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-02-08
DESCRIPTION
  Fonctions liées aux configurations (configs.csv)

"""

import pygame
import csv
import globals
import util

"""
Type de données:
dictionnaire configurations:
  "Longueur initiale" (int) : longueur initiale de la fenêtre
  "Hauteur initiale" (int) : hauteur initiale de la fenêtre
  "Plein ecran" (int) : 1 = plein écran, 0 = fenêtré
  "Autosave" (int) : 1 = activé, 0 = désactivé
"""

# valeurs par défauts
default_values = {
  "Longueur initiale": 800,
  "Hauteur initiale": 600,
  "Plein ecran": 1,
  "Autosave": 1,
}

def init():
  """
  Charge les configurations depuis le fichier configuration.
  
  Args:
  
  Returns:
    NoneType
  """
  # lire les configurations
  configs = read_configs()
  if configs == -1:
    # charger les valeurs par défaut si il y
    # une erreur de lecture
    print("Erreur de la lecture des configuration: Chargement des valeurs par défault")
    configs = default_values
  
  globals.gameState["configs"] = configs

def read_configs():
  """
  Analyse et lit le fichier configs CSV.
  
  Args:
  
  Returns:
    int : si la fonction retourne -1 alors il y a eu une erreur
      durant la lecture et l'analyse du fichier.
     *dictionnaire configurations : si la fonction s'est bien passé.
  """
  if not util.file_exists(globals.CONFIG_PATH):
    return -1
  
  # lire le fichier configs.csv
  file = open(globals.CONFIG_PATH, mode='r')
  lines = file.readlines()
  res = {}
  
  if len(lines) == 0:
    return -1
  
  # récuperer le noms des clés
  keys = util.ignore_newline(lines[0]).split(',')
  if len(keys) != 2 or "Setting" not in keys or "Value" not in keys:
    return -1 # vérifie que l'en-tête est conforme
  
  for i in range(1, len(lines)): # éviter de relire la première ligne
    elements = util.ignore_newline(lines[i]).split(',')
    if elements[0] not in default_values:
      file.close()
      return -1 # vérifie que chaque configurations existent
      
    if not util.is_int(elements[1]):
      file.close()
      return -1
    
    res[elements[0]] = int(elements[1])

  file.close()
  return res