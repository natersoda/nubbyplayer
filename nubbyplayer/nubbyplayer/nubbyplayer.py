from mousefunctions import atimg
from mousefunctions import changedloc
from mousefunctions import locate
from mousefunctions import moveto
from enum import Enum
import pyautogui
import pynput
from pynput.mouse import Button, Controller
import time

mouse = Controller()

throwaway = 0
state = 0
shoploops = 0

shootingstate = 1
bossstate = 2
perkstate = 3
clawmachinestate = 4
shopstate = 5
newslotstate = 6
newzonestate = 7
openslotstate = 8
perkselectstate = 9
playagainstate = 10
specialstate = 11
skip = 12

def mainstate():
    state = 0
    try:
        locate("shooting", .7)
        state = shootingstate
    except: 
        throwaway = 1
    return state

def checkstate():
    state = 0
    try:
        locate("boss", .6)
        state = bossstate
    except: 
        throwaway = 1
    try:
        locate("perk", .8)
        state = perkstate
    except: 
        throwaway = 1
    try:
        locate("clawmachine", .6)
        state = clawmachinestate
    except: 
        throwaway = 1
    try:
        locate("shop", .6)
        state = shopstate
    except:     
        throwaway = 1
    try:
        locate("newzone", .6)
        state = newzonestate
    except:     
        throwaway = 1
    try:
        locate("perkselect", .75)
        state = perkselectstate
    except:     
        throwaway = 1
    try:
        locate("playagain", .6)
        state = playagainstate
    except:     
        throwaway = 1
    try:
        locate("special", .8)
        state = specialstate
    except:     
        throwaway = 1
    try:
        locate("timesave", .8)
        state = skip
    except:     
        throwaway = 1
    return state

def checkshop():
    shoptemp = 0
    try:
        locate("openslot", .6)
        shoptemp = openslotstate
    except:     
        throwaway = 1
    try:
        locate("newslot", .8)
        shoptemp = newslotstate
    except:     
        throwaway = 1
    return shoptemp

try:
    while True:
        # try to find state of game
        state = mainstate()
        if state != shootingstate:
            state = checkstate()
        #print(state)
        if state == shootingstate:
            print("shooting nubby")
            try:
               changedloc("shooting", .7, 450, -250)
               mouse.press(Button.right)
               mouse.press(Button.left)
               time.sleep(.5)
               mouse.release(Button.right)
               mouse.release(Button.left)
            except:
                throwaway = 1
        elif state == bossstate:
            print("waiting to okay the boss")
            try:
               atimg("boss", .7)
               time.sleep(.1)
               mouse.press(Button.left)
               time.sleep(.1)
               mouse.release(Button.left)
            except:
                throwaway = 1
        elif state == perkstate:
            print("open capsule")
            try:
               atimg("perk", .7)
               time.sleep(.1)
               mouse.press(Button.left)
               time.sleep(.1)
               mouse.release(Button.left)
            except:
                throwaway = 1
        elif state == clawmachinestate:
            print("gambling")
            try:
               atimg("clawmachine", .7)
               time.sleep(.1)
               mouse.press(Button.left)
               time.sleep(.1)
               mouse.release(Button.left)
            except:
                throwaway = 1
        elif state == shopstate:
            print("spending money:")
            try:
               changedloc("shop", .7, 120, -335)
               time.sleep(.1)
               mouse.press(Button.left)
            except:
                throwaway = 1
            time.sleep(.8)
            state = checkshop()
            if state == openslotstate:
                print("holding item")
                moveto("openslot",.7)
                time.sleep(.1)
                mouse.release(Button.left)
            elif state == newslotstate:
                print("items not maxed")
                mouse.release(Button.left)
                mouse.press(Button.left)
                mouse.release(Button.left)
            mouse.release(Button.left)
            shoploops += 1
        elif state == specialstate:
            print("special stage")
            try:
               atimg("special", .7)
               time.sleep(.1)
               mouse.press(Button.left)
               time.sleep(.1)
               mouse.release(Button.left)
            except:
                throwaway = 1
        elif state == newzonestate:
            print("new zone")
            try:
               atimg("newzone", .7)
               time.sleep(.1)
               mouse.press(Button.left)
               time.sleep(.1)
               mouse.release(Button.left)
            except:
                throwaway = 1
        elif state == perkselectstate:
            print("selecting perk")
            try:
               changedloc("perkselect", .7, -150, 400)
               time.sleep(.1)
               mouse.press(Button.left)
               time.sleep(.1)
               mouse.release(Button.left)
            except:
                throwaway = 1
        elif state == playagainstate:
            print("run over :(")
            try:
               atimg("playagain", .7)
               time.sleep(.1)
               mouse.press(Button.left)
               time.sleep(.1)
               mouse.release(Button.left)
            except:
                throwaway = 1
        elif state == skip:
            time.sleep(.1)
            mouse.press(Button.left)
            time.sleep(.1)
            mouse.release(Button.left)
        if shoploops == 3:
            print("attempted to leave shop")
            shoploops = 0
            try:
               atimg("exit", .7)
               time.sleep(.1)
               mouse.press(Button.left)
               time.sleep(.1)
               mouse.release(Button.left)
            except:
                print("couldnt find exit")

        # if shooting either go for eye highlight or center mid
        # if stuck on boss screen click okay then set state to shooting
        # if in perk select go with right most perk
        # if claw machine skip
        # if shop complex
            # (shop) user input for now to check rest while thinking of input
except KeyboardInterrupt:
    print("keyboard interrupt, program ended")
