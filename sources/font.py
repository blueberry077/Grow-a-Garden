#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE font.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-25
DESCRIPTION
  Fonctions liées aux polices d'écriture

"""

import pygame
import globals
import util
import fault

"""
Type de données:
dictionnaire de police:
  "font" (pygame.font.Font) : police Pygame
  "size" (int) : taille de la police
"""

def init():
  """
  Initialise le système font de Pygame.
  
  Args:
  
  Returns:
    NoneType
  """
  pygame.font.init()

def new(fontname, size):
  """
  Crée une nouvelle police d'écriture à partir d'un fichier
  donné et d'un taille.
  
  Args:
    fontname (str) : chemin de la police d'écriture.
    size (int) : taille de la police d'écriture.
  
  Returns:
    dictionnaire de police
  """
  if util.file_exists(fontname) == False:
    fault.report_fatal("font.py:\nFichier police introuvable.\n" + fontname)
    
  font = {}
  font["font"] = pygame.font.Font(fontname, size)
  font["size"] = size
  return font

def new_sysfont(fontname, size):
  """
  Crée une nouvelle police d'écriture à partir d'un
  nom de police système donné et d'un taille.
  
  Args:
    fontname (str) : nom de la police système.
      ex: "Arial", "Impact"
    size (int) : taille de la police d'écriture.
  
  Returns:
    dictionnaire de police
  """
  font = {}
  font["font"] = pygame.font.SysFont(fontname, size)
  font["size"] = size
  return font