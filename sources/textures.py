#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE textures.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-28
DESCRIPTION
  Fonctions liées aux textures

"""

import pygame
import globals
import util
import fault

"""
Type de données:
dictionnaire de texture:
  "surface" (pygame.Surface) : surface Pygame de la texture
  "width" (int) : largeur de l'image
  "height" (int) : hauteur de l'image
"""

# Adding Images (Blitting) - PyGame Thursdays 4 - Codemy.com
# https://www.youtube.com/watch?v=GRbKoGwfsCw
def new(filename):
  """
  Crée une nouvelle texture à partir d'un fichier
  image donné.
  
  Args:
    filename (str): chemin du ficher image
  
  Returns:
    dictionnaire de texture
  """
  if util.file_exists(filename) == False:
    fault.report_fatal("textures.py:\nFichier texture introuvable.\n" + filename)
    
  surface = pygame.image.load(filename)
  pos = surface.get_size()
  tex = {
    "surface": surface,
    "width": pos[0],
    "height": pos[1],
  }
  return tex
