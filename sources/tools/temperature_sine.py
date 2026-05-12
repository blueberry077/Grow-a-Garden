#Projet : Grow-a-Garden
#Auteurs : Marc-Daniel DALEBA

"""

Grow-a-Garden | Tools
Copyright (C) 2026 Marc-Daniel DALEBA & Lucas LALLEMAND
Licensed under the GNU General Public License v3 (GPL-3.0)

FILE temperature_sine.py
AUTHOR Marc-Daniel DALEBA
DATE 2026-02-24
DESCRIPTION
  Programme qui teste la fonction température.

"""

import sys
import math
import random
import matplotlib.pyplot as plt
import numpy as np

def lerp(t, a, b):
  return (b - a) * t + a

def smoothstep_f(t, a, b):
  # TODO: Transformer en LUT de 0 à 1 avec un pas de 0.01
  t = 462*t**6 - 1980*t**7 + 3465*t**8 - 3080*t**9 + 1386*t**10 - 252*t**11
  return (b - a) * t + a

DAYS_COUNT = 365

t = [i for i in range(DAYS_COUNT)]

TEMP_WINTER = 3
TEMP_SPRING = 18
TEMP_SUMMER = 28
TEMP_FALL   = 12

seasons = (
  (TEMP_WINTER, 31 + 31 + 28),
  (TEMP_SPRING, 31 + 30 + 31),
  (TEMP_SUMMER, 30 + 31 + 31),
  (TEMP_FALL,   30 + 31 + 30),
)

temp = []
for i in range(DAYS_COUNT):
  i = (i - 37) % DAYS_COUNT
  temperature = 11
  days = 0
  if i >= days: # Hiver
    num_days = seasons[0][1]
    temperature = smoothstep_f((i-days)/num_days, TEMP_WINTER, TEMP_SPRING)
    days += num_days
  
  if i >= days: # Printemps
    num_days = seasons[1][1]
    temperature = smoothstep_f((i-days)/num_days, TEMP_SPRING, TEMP_SUMMER)
    days += num_days
  
  if i >= days: # Eté
    num_days = seasons[2][1]
    temperature = smoothstep_f((i-days)/num_days, TEMP_SUMMER, TEMP_FALL)
    days += num_days
  
  if i >= days: # Automne
    num_days = seasons[3][1]
    temperature = smoothstep_f((i-days)/num_days, TEMP_FALL, TEMP_WINTER)
    days += num_days
  
  print((i-(days-num_days))/num_days)
  temp.append(temperature)

fig, ax = plt.subplots()
ax.plot(t, temp)

# Lignes des saisons
sum = 0
seasons_vlines = []
for i in range(4):
  seasons_vlines.append(sum)
  sum += seasons[i][1]
ax.vlines(seasons_vlines, -30, 30, colors='r')

# Lignes des aléas pour chaque saisons

ax.set_ylim(-30, 30)
plt.show()