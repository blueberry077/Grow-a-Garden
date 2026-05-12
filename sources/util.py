#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE util.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-01-25
DESCRIPTION
  Fonctions utilitaires

"""

import os
import math
import random
import globals

import lzma

# OUTILS

counter = 0
def reset(value):
  """
  Réinitialise le compteur global utilisé pour générer
  des valeurs incrémentales.
  
  Args:
    value (int) : nouvelle valeur du compteur
  
  Returns:
    int : valeur du compteur après réinitialisation
  """
  global counter
  counter = value
  return value

def inc():
  """
  Incrémente le compteur global et renvoie sa valeur.
  
  Args:
  
  Returns:
    int : nouvelle valeur du compteur
  """
  global counter
  counter += 1
  return counter

def step_to(value, step, stop):
  """
  Fait évoluer une valeur vers une limite donnée.
  
  Args:
    value (int/float) : valeur actuelle
    step (int/float) : incrément appliqué à chaque appel
    stop (int/float) : valeur limite
  
  Returns:
    int/float : nouvelle valeur après application du pas
  """
  if step > 0:
    if value >= stop:
      return stop
  elif step < 0:
    if value <= stop:
      return stop
  return value + step

def not_bool(value):
  """
  Renvoie l'inverse booléen d'une valeur.
  
  Args:
    value (bool)
  
  Returns:
    bool
  """
  if value:
    return False
  return True

def fr2sec(frames):
  """
  Convertit un nombre de frames en secondes.
  
  Args:
    frames (int/float) : nombre de frames
  
  Returns:
    float : durée correspondante en secondes
  """
  return frames / globals.TARGET_FPS

def sec2fr(seconds):
  """
  Convertit un nombre de secondes en frames.
  
  Args:
    seconds (int/float) : durée en secondes
  
  Returns:
    float : nombre de frames correspondant
  """
  return seconds * globals.TARGET_FPS

# COMPRESSION

def compress(text):
  """
  Compresse une chaîne de caractères avec l'algorithme LZMA.
  
  Args:
    text (str) : texte à compresser
  
  Returns:
    bytes : données compressées
  """
  return lzma.compress(text.encode("utf-8"))

def decompress(compressed):
  """
  Décompresse des données compressées avec LZMA.
  
  Args:
    compressed (bytes) : données compressées
  
  Returns:
    str : texte décompressé
  """
  return lzma.decompress(compressed).decode("utf-8")

# FICHIERS

def rel_path(path):
  """
  Renvoie le chemin absolu à partir d'un chemin relatif
  
  Args:
    path (list): chemin relatif sous forme de liste
      exemple: ["..", "docs", "index.html"]
  
  Returns:
    str: chemin absolu.
  """
  # https://stackoverflow.com/questions/918154/relative-paths-in-python
  # https://trophees-nsi.fr/media/pages/ressources/50e1b135bd-1762177827/2025.11.03_trophees-nsi-2026_reglement.pdf
  dirname = os.path.dirname(__file__)
  res = os.path.join(dirname, os.sep.join(path))
  return res

def file_exists(path):
  """
  Renvoie si un fichier existe.
  
  Args:
    path (str): Le chemin du fichier à vérifier.
  
  Returns:
    bool
  """
  return os.path.exists(path)

# TRIGONOMETRIE

def to_rad(angle):
  """
  Convertit un angle en degrés vers des radians.
  
  Args:
    angle (int/float) : angle en degrés
  
  Returns:
    float : angle en radians
  """
  return math.radians(angle);

def to_deg(angle):
  """
  Convertit un angle en radians vers des degrés.
  
  Args:
    angle (int/float) : angle en radians
  
  Returns:
    float : angle en degrés
  """
  return math.degrees(angle);

def cos_deg(angle):
  """
  Renvoie le cosinus d'un angle exprimé en degrés.
  
  Args:
    angle (int/float) : angle en degrés
  
  Returns:
    float : cosinus de l'angle
  """
  return math.cos(to_rad(angle))

def sin_deg(angle):
  """
  Renvoie de sinus d'un angle (en degrés)
  
  Args:
    angle (int/float): angle (en degrés)
  
  Returns:
    float: sinus de `angle`
  """
  return math.sin(to_rad(angle))

# NOMBRES

def abs(x):
  """
  Renvoie la valeur absolue de `x`.
  
  Args:
    x (int/float)
  
  Returns:
    même type que `x`: valeur absolue de `x`
  """
  if x < 0:
    return -x
  return x

def mod_float(x, mod):
  """
  Renvoie le modulo d'un nombre décimal.
  
  Args:
    x (int/float) : valeur
    mod (int/float) : modulo
  
  Returns:
    int/float : résultat du modulo
  """
  if mod <= 0:
    return 0
  
  while x < 0:
    x += mod
  
  while x >= mod:
    x -= mod
    
  return x

def clamp(x, mini, maxi):
  """
  Limite une valeur entre deux bornes.
  
  Args:
    x (int/float) : valeur
    mini (int/float) : minimum
    maxi (int/float) : maximum
  
  Returns:
    int/float : valeur bornée
  """
  if x < mini: return mini
  if x > maxi: return maxi
  return x

def number_wrap(x, mini, maxi):
  """
  Fait boucler une valeur dans un intervalle donné.
  
  Args:
    x (int/float) : valeur
    mini (int/float) : borne minimale
    maxi (int/float) : borne maximale
  
  Returns:
    int/float : valeur dans l'intervalle
  """
  return mini + mod_float(x - mini, maxi-mini)

def above_zero(x):
  """
  Empêche une valeur d'être négative.
  
  Args:
    x (int/float)
  
  Returns:
    int/float : valeur positive ou nulle
  """
  if x < 0:
    return 0
  return x

# https://iquilezles.org/articles/smin/
def smin(a, b, k): # root
  """
  Calcule une interpolation "smin" entre deux valeurs.

  Args:
    a (float/int) : valeur de départ
    b (float/int) : valeur d'arrivée
    k (float) : facteur de "lissage" (plus grand = transition plus douce)

  Returns:
    float : valeur minimale lissée entre a et b
  """
  d = b - a
  return (a + b - math.sqrt(d**2 + k)) / 2

def dec_precis(x, decimals):
  """
  Tronque un nombre décimal à un nombre donné de décimales.
  
  Args:
    x (float) : valeur
    decimals (int) : nombre de décimales
  
  Returns:
    float : valeur tronquée
  """
  tenth = 10**decimals
  return int(x * tenth) / tenth

# COULEURS

# FONCTIONS MATHS

def average(numarray):
  """
  Renvoie la moyenne d'une liste de nombres.
  
  Args:
    numarray (list[int/float]) : liste de valeurs
  
  Returns:
    float : moyenne des valeurs
  """
  sum = 0
  for e in numarray:
    sum += e
  return sum / len(numarray)

def normalize(numarray):
  """
  Normalise une liste de nombres pour que leur somme fasse 1.
  
  Args:
    numarray (list[int/float]) : liste de valeurs
  
  Returns:
    list[float] : liste normalisée
  """
  res = []
  length = 0
  for e in numarray: length += e
  for e in numarray: res.append(e/length)
  return res

# interlopation linéaire simple
def lerp(t, a, b):
  """
  Effectue une interpolation linéaire entre deux valeurs.
  
  Args:
    t (float) : facteur d'interpolation (0 à 1)
    a (int/float) : valeur de départ
    b (int/float) : valeur d'arrivée
  
  Returns:
    int/float : valeur interpolée
  """
  if t <= 0:
    return a
  if t >= 1:
    return b
  return a + t * (b - a)

SMOOTHSTEP_11TH_LUT = [
  # Table de correspondance de la fonction smoothstep de degrés 11
  # f(t) = 462*t**6 - 1980*t**7 + 3465*t**8 - 3080*t**9 + 1386*t**10 - 252*t**11
  # pour t allant de 0 à 1 avec un pas de .01
  0, 4.4254343383480005e-10, 2.7120741181030405e-08, 2.9570897681503557e-07,
  1.5898640480468994e-06, 5.801345058593753e-06, 1.6564115759033553e-05, 3.992476631525724e-05,
  8.500149873708894e-05, 0.00016459292554947566, 0.0002957060799999999, 0.00049998037242909,
  0.0008039907946370426, 0.0012394195144127566, 0.0018430901570849706, 0.002656863580253905,
  0.003727397850989777, 0.005105778469969013, 0.006847027691477576, 0.009009504098156075,
  0.01165420544000001, 0.01484398917266124, 0.018642726163718232, 0.023114403709482225,
  0.028322194350266366, 0.034327507019042997, 0.04118903683622168, 0.04896182940006123,
  0.057696374745145725, 0.06743774527655505, 0.0782247909600001, 0.09008940388240447,
  0.1030558630163425, 0.1171402686475109, 0.13235007447814523, 0.1486837239211135,
  0.16613039556843062, 0.18466986127225848, 0.20427245873317582, 0.22489917896571865,
  0.24650186752000097, 0.26902353689469005, 0.2923987861938414, 0.31655432277011475,
  0.34140957937083, 0.3668774191711523, 0.3928649200495806, 0.4192742285427531,
  0.4460034731166034, 0.4729477257149737, 0.500000000000001, 0.5270522742850223,
  0.553996526883397, 0.5807257714572496, 0.6071350799504218, 0.6331225808288463,
  0.6585904206291688, 0.6834456772298849, 0.7076012138061643, 0.7309764631053074,
  0.7534981324799999, 0.7751008210342734, 0.795727541266825, 0.8153301387277341,
  0.8338696044315652, 0.8513162760789004, 0.8676499255218739, 0.8828597313524851,
  0.8969441369836328, 0.9099105961176184, 0.9217752090400069, 0.9325622547234262,
  0.9423036252548673, 0.951038170599932, 0.9588109631637636, 0.9656724929809446,
  0.971677805649751, 0.9768855962904794, 0.9813572738362986, 0.9851560108272928,
  0.9883457945599474, 0.9909904959017837, 0.9931529723085681, 0.9948942215298189,
  0.9962726021491193, 0.9973431364197651, 0.9981569098427983, 0.9987605804858077,
  0.9991960092054484, 0.999500019627547, 0.9997042939200043, 0.9998354070744853,
  0.9999149985010121, 0.999960075233318, 0.999983435884019, 0.9999941986552869,
  0.999998410135845, 0.9999997042908717, 0.9999999728792659, 0.999999999556934,
  0.9999999999999716
]
def smoothstep_f(t, a, b):
  """
  Interpolation smoothstep utilisant une table de correspondance.
  
  Args:
    t (float) : facteur d'interpolation (0 à 1)
    a (int/float) : valeur de départ
    b (int/float) : valeur d'arrivée
  
  Returns:
    float : valeur interpolée
  """
  idx = int(t * 100)
  if idx < 0:    return 0
  if idx >= 100: return 1
  res = SMOOTHSTEP_11TH_LUT[idx]
  return (b - a) * res + a

def smoothstep(x):
  """
  Fonction smoothstep classique entre 0 et 1.
  
  Args:
    x (float) : entre 0 et 1
  
  Returns:
    float
  """
  # https://en.wikipedia.org/wiki/Smoothstep#:~:text=Smoothstep%20is%20a%20family%20of,game%20engines%2C%20and%20machine%20learning.&text=The%20function%20depends%20on%20three,smaller%20than%20the%20right%20edge.
  if x <= 0:
    return 0
  if x >= 1:
    return 1
  return x**2 * (3 - 2 * x)

# https://easings.net/
def easeOutCubic(x):
  """
  Fonction d'easing "ease-out" cubique.
  
  Args:
    x (float) : valeur d'interpolation entre 0 et 1
  
  Returns:
    float : valeur interpolée
  """
  return 1 - (1 - x) ** 3
  
def easeOutQuart(x):
  """
  Fonction d'easing "ease-out" quartique.
  
  Args:
    x (float) : valeur d'interpolation entre 0 et 1
  
  Returns:
    float : valeur interpolée
  """
  return 1 - (1 - x) ** 4

def easeOutExpo(x):
  """
  Fonction d'easing "ease-out" exponentielle.
  
  Args:
    x (float) : valeur d'interpolation entre 0 et 1
  
  Returns:
    float : valeur interpolée
  """
  if x == 1:
    return 1
  return 1 - 2 ** (-10 * x)

def easeLinear(x):
  """
  Fonction d'easing linéaire.
  
  Args:
    x (float) : valeur d'interpolation entre 0 et 1
  
  Returns:
    float : valeur interpolée
  """
  return x * 1

# CHAINES DE CARACTERES

def ignore_newline(s):
  """
  Enlève le "\n" et "\r" dans une chaine de caractère
  
  Args:
    s (str): chaine de base
  
  Returns:
    str: chaine sans "\n" et "\r"
  """
  res = ""
  for ch in s:
    if ch not in "\n\r":
      res += ch
  return res

def is_int(s):
  """
  Renvoie si une chaîne de caractère peut être convertie en entier
  
  Args:
    s (str): chaine à vérifier
  
  Return:
    Boolean
  """
  for ch in s:
    if ch < "0" or ch > "9":
      return False
  return True

def letter2idx(letter):
  """
  Convertit une lettre majuscule en nombre entre 0 et 25.
  
  Args:
    letter (str): lettre majuscule latine ("A" à "Z")
  
  Return:
    int: numéro correspondant à l'emplacement de la
         lettre dans l'alphabet à partir de 0.
    exemple:
      >>> letter2idx("A")
      0
      >>> letter2idx("G")
      6
  """
  return ord(letter) - ord("A")

def money_str(price):
  """
  Renvoie une prix sous forme de chaine de caractère.
  
  Args:
    price (int/float): prix
  
  Returns:
    str: chaîne du prix avec le monnaie.
    exemple:
      money_str(15) -> $15
      money_str(64) -> $64
  """
  if globals.CURRENCY[1] == globals.CURRENCY_LEFT:
    return globals.CURRENCY[0] + str(price)
  return str(price) + globals.CURRENCY[0]

# ALEATOIRE

def rand():
  """
  Renvoie un entier aléatoire sur 32 bits.
  
  Args:
  
  Returns:
    int
  """
  return random.randint(0, globals.MAX_UINT32)

def random_sign():
  """
  Renvoie un signe aléatoire.
  
  Return:
    int: -1 pour négatif et 1 pour positif
  """
  if random.randint(0, 1) == 0:
    return -1
  return 1

def random_float_positive(decimales):
  """
  Renvoie un nombre décimal aléatoire entre 0 et 1
  
  Args:
    decimales (int): le nombre de décimales après la virgule
  
  Return:
    float: nombre décimales en 0 et 1 avec `decimales` décimales
  """
  max_nb = 10 ** decimales
  number = random.randint(0, max_nb)
  return number / max_nb

def random_float(decimales):
  """
  Renvoie un nombre décimal aléatoire entre -1 et 1
  
  Args:
    decimales (int): le nombre de décimales après la virgule
  
  Return:
    float: nombre décimales en -1 et 1 avec `decimales` décimales
  """
  return random_float_positive(decimales) * random_sign()

# COORDONNEES

def norm2screen(x, y):
  """
  Convertit des coordonnées normalisées (de 0 à 1)
  en coordonnées écran.
  
  Args:
    x (float): position x (0=tout à gauche, 1=tout à droite)
    y (float): position y (0=tout en haut, 1=tout en bas)
  
  Return:
    tuple(int, int): coordonnées écran
  """
  return (int(x * globals.gameState["width"]),
          int(y * globals.gameState["height"]))

def in_rect(x, y, rectx, recty, rectw, recth):
  """
  Renvoie si un point (x, y) est situé dans une zone rectangulaire.
  
  Args:
    x (int): position x du point
    y (int): position y du point
    rectx (int): position x du coin en haut à gauche du rectangle
    recty (int): position y du coin en haut à gauche du rectangle
    rectw (int): largeur du rectangle
    recth (int): hauteur du rectangle
  
  Return:
    bool
  """
  return x >= rectx and x < (rectx + rectw) and \
         y >= recty and y < (recty + recth)

def in_bounds(x, y, x0, y0, x1, y1):
  """
  Renvoie si un point est situé dans une zone rectangulaire
  définie par deux coins.
  
  Args:
    x (int) : position x du point
    y (int) : position y du point
    x0 (int) : coin haut gauche x
    y0 (int) : coin haut gauche y
    x1 (int) : coin bas droit x
    y1 (int) : coin bas droit y
  
  Returns:
    bool
  """
  return x >= x0 and x < x1 and \
         y >= y0 and y < y1