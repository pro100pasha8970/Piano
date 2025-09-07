import pygame
from pygame import mixer

def load_sound(keys):
    sounds = {}
    for key, filename in keys.iyems():
        sounds[key] = mixer.Sound(f"assets/sound/{filename}")
    return sounds
