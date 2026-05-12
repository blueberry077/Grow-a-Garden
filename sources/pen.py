#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA, Lucas LALLEMAND

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE pen.py
AUTHOR Marc-Daniel DALEBA, Lucas LALLEMAND
DATE 2026-01-25
DESCRIPTION
  Fonctions liées au dessin

"""

import pygame
import globals

# ECRAN

def clear_screen(color):
  '''
  Remplit l'écran avec une couleur donnée.
  
  Args:
    color (tuple[int, int, int]) : couleur

  Returns:
    NoneType
  '''
  globals.gameState["screen"].fill(color)

def blit(surface, x, y):
  '''
  Copie une surface Pygame à l'écran.
  
  Args:
    surface (pygame.Surface) : surface Pygame
    x (int/float) : position x
    y (int/float) : position y

  Returns:
    NoneType
  '''
  globals.gameState["screen"].blit(surface, (x, y))

# TEXTURES

def draw_texture(texture, x, y):
  '''
  Dessine une texture donnée à un endroit donné.
  
  Args:
    texture (dictionnaire de texture) : 
    x (int/float) : position x
    y (int/float) : position y

  Returns:
    NoneType
  '''
  globals.gameState["screen"].blit(texture["surface"], (x, y))

# FORMES

def draw_circle(x, y, radius, color):
  '''
  Dessine un cercle avec une taille donnée.
  
  Args:
    x (int/float) : position x
    y (int/float) : position y
    radius (int) : rayon du cercle
    color (tuple[int, int, int]) : couleur

  Returns:
    NoneType
  '''
  pygame.draw.circle(
    globals.gameState["screen"],
    color,
    (x, y),
    radius
  )

def draw_circle_border(x, y, radius, thickness, color):
  '''
  Dessine un cercle avec une bordure.
  
  Args:
    x (int/float) : position x
    y (int/float) : position y
    radius (int) : rayon du cercle
    thickness (int) : épaisseur de la bordure 
    color (tuple[int, int, int]) : couleur

  Returns:
    NoneType
  '''
  if len(color) == 4:
    # transparence
    surf = pygame.Surface((radius*2,radius*2), pygame.SRCALPHA)
    pygame.draw.circle(
      surf,
      color,
      (radius, radius),
      radius,
      width=int(thickness)
    )
    blit(surf, x - radius, y - radius)
  else:
    pygame.draw.circle(
      globals.gameState["screen"],
      color,
      (x, y),
      radius,
      width=int(thickness)
    )

def draw_line(x0, y0, x1, y1, thickness, color):
  '''
  Dessine une ligne.
  
  Args:
    x0 (int/float) : position x du départ
    y0 (int/float) : position y du départ
    x1 (int/float) : position x de l'arrivée
    y1 (int/float) : position y de l'arrivée
    thickness (int) : épaisseur de la ligne
    color (tuple[int, int, int]) : couleur

  Returns:
    NoneType
  '''
  pygame.draw.line(
    globals.gameState["screen"],
    color,
    (x0, y0),
    (x1, y1),
    width=int(thickness)
  )

def draw_rectangle_fill(x, y, width, height, radius, color):
  '''
  Dessine un rectangle rempli.
  
  Args:
    x (int) : position x du coin haut-gauche
    y (int) : position y du coin haut-gauche
    width (int) : largeur du rectangle
    height (int) : hauteur du rectangle
    radius (int) : rayon des coins
    color (tuple[int, int, int, (int)]) : couleur RGB(A)

  Returns:
    NoneType
  '''
  if len(color) == 4:
    # transparence
    surf = pygame.Surface((width+20,height+20), pygame.SRCALPHA)
    pygame.draw.rect(
      surf,
      color,
      (10, 10, width, height),
      border_radius=int(radius)
    )
    blit(surf, x - 10, y - 10)
    return
    
  pygame.draw.rect(
    globals.gameState["screen"],
    color,
    (x, y, width, height),
    border_radius=int(radius)
  )

def draw_rectangle_border(x, y, width, height, thickness, radius, color):
  '''
  Dessine la bordure d'un rectangle.
  
  Args:
    x (int) : position x du coin haut-gauche
    y (int) : position y du coin haut-gauche
    width (int) : largeur du rectangle
    height (int) : hauteur du rectangle
    thickness (int) : épaisseur de la bordure
    radius (int) : rayon des coins
    color (tuple[int, int, int, (int)]) : couleur RGB(A)

  Returns:
    NoneType
  '''
  if len(color) == 4:
    # transparence
    surf = pygame.Surface((width+20,height+20), pygame.SRCALPHA)
    pygame.draw.rect(
      surf,
      color,
      (10, 10, width, height),
      border_radius=int(radius),
      width=int(thickness)
    )
    blit(surf, x - 10, y - 10)
  else:
    pygame.draw.rect(
      globals.gameState["screen"],
      color,
      (x, y, width, height),
      border_radius=int(radius),
      width=int(thickness)
    )

# POLICE

TEXT_ALIGN_RIGHT  = 0
TEXT_ALIGN_CENTER = 1
TEXT_ALIGN_LEFT   = 2

# https://stackoverflow.com/questions/78465168/how-do-i-draw-text-thats-right-aligned-in-pygame
# pour le système d'alignement du texte
def draw_text(text, font, x, y, color, alignment):
  '''
  Dessine un texte.
  
  Args:
    text (str) : texte à dessiner
    font (dictionnaire de police) : police d'écriture
    x (int) : position x
    y (int) : position y
    color (tuple[int, int, int, (int)]) : couleur RGB(A)
    alignment (int) : alignement du texte

  Returns:
    NoneType
  '''
  lines = text.split("\n")
  for line in lines:
    surface = font["font"].render(line, True, color)
    size = surface.get_size()
    if alignment == TEXT_ALIGN_RIGHT:
      globals.gameState["screen"].blit(surface, surface.get_rect(topright = (x, y)))
    elif alignment == TEXT_ALIGN_CENTER:
      globals.gameState["screen"].blit(surface, surface.get_rect(center = (x, y)))
    else: # sûrement un texte aligné à gauche
      globals.gameState["screen"].blit(surface, (x, y))
    y += size[1]

def draw_text_background(text, font, x, y, padding, radius, color_fg, color_bg, alignment):
  '''
  Dessine un texte avec un arrière-plan.
  
  Args:
    text (str) : texte à dessiner
    font (dictionnaire de police) : police d'écriture
    x (int) : position x
    y (int) : position y
    padding (int) : espacement
    radius (int) : rayon des coins
    color_fg (tuple RGB[int, int, int]) : couleur du texte RGB
    color_bg (tuple RGB[int, int, int]) : couleur de l'arrière plan RGB
    alignment (int) : alignement du texte

  Returns:
    NoneType
  '''
  # Calculer la taille de la zone de text
  lines = text.split("\n")
  surf_size_width = 0
  surf_size_height = 0
  for line in lines:
    surface = font["font"].render(line, True, color_fg)
    size = surface.get_size()
    surf_size_height += size[1]
    if size[0] > surf_size_width:
      surf_size_width = size[0]
  
  # fond derrière
  draw_rectangle_fill(
    (x-surf_size_width/2)-padding,
    (y-surf_size_height/4)-padding,
    surf_size_width+padding*2,
    surf_size_height+padding*2,
    radius,
    color_bg
  )
  
  # texte
  draw_text(text, font, x, y, color_fg, alignment)