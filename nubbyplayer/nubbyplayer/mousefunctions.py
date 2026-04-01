import pyautogui
import pynput
from pynput.mouse import Button, Controller
import time

mouse = Controller()

def moveto(name, confident):
    location = pyautogui.locateOnScreen(f'{name}.png', confidence=confident)
    location_center = pyautogui.center(location)
    x, y = location_center
    pyautogui.moveTo(x, y)

def locate(name, confident):
    location = pyautogui.locateOnScreen(f'{name}.png', confidence=confident)
    location_center = pyautogui.center(location)
    x, y = location_center

def atimg(name, confident):
    location = pyautogui.locateOnScreen(f'{name}.png', confidence=confident)
    location_center = pyautogui.center(location)
    x, y = location_center
    pyautogui.moveTo(x, y)
    mouse.click(Button.left)

def changedloc(name, confident, xshift, yshift):
    location = pyautogui.locateOnScreen(f'{name}.png', confidence=confident)
    location_center = pyautogui.center(location)
    x, y = location_center
    y = y - yshift
    x = x - xshift
    pyautogui.moveTo(x, y)
    mouse.click(Button.left)
