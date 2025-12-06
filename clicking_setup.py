
import pyautogui as gui
import time

gui.position()
print(gui.position())

def close_window():
    gui.click(1890,22)

def app_opener(app_name):
    gui.press("win")
    this=str(app_name)
    gui.typewrite(this, interval=0.2)#
    time.sleep(0.1)
    gui.press('enter')

def browse_search(browse_words):
    app_opener("firefox")
    time.sleep(2)
    this_2=str(browse_words)
    gui.typewrite(this_2, interval=0.1)#
    time.sleep(0.1)
    gui.press('enter')
    time.sleep(1)





def easter_egg():
    gui.press("win")
    gui.typewrite("paint", interval=0.2)
    time.sleep(0.1)
    gui.press('enter')
    time.sleep(2)
    speed_paint=0.001
    gui.moveTo(660, 750, duration=speed_paint)
    gui.dragTo(660,450,duration=speed_paint)
    gui.dragTo(960, 450, duration=speed_paint)
    gui.dragTo(960, 750, duration=speed_paint)
    gui.dragTo(660, 750, duration=speed_paint)
    gui.dragTo(660, 450, duration=speed_paint)
    gui.moveTo(860, 550, duration=speed_paint)
    gui.dragTo(860, 500, duration=speed_paint)
    gui.moveTo(760, 550, duration=speed_paint)
    gui.dragTo(760, 500, duration=speed_paint)
    gui.moveTo(730, 690, duration=speed_paint)
    gui.dragTo(730, 710, duration=speed_paint)
    gui.dragTo(870, 710, duration=speed_paint)
    gui.dragTo(870, 690, duration=speed_paint)
    gui.moveTo(309, 94, duration=speed_paint)
    gui.click()
    gui.moveTo(962, 80, duration=speed_paint)
    gui.click()
    gui.moveTo(700, 700, duration=speed_paint)
    gui.click()
    gui.click()
    gui.moveTo(791, 88, duration=speed_paint)
    gui.click()
    gui.moveTo(1086, 331, duration=speed_paint)
    gui.click()
    gui.click()

def delete(previous_words):
    previous_words=str(previous_words)
    list_o_char=len(list(previous_words))+1
    print(list_o_char)
    i=1
    for i in range(list_o_char):
        i = i + 1
        gui.press('backspace')


def typer(typed_words):
    this_1=str(typed_words)
    gui.typewrite(this_1+' ', interval=0.1)

def enter():
    gui.press('enter')

def tab(num_o_tims):
    for i in range(num_o_tims):
        gui.press('tab')

def back_tab(num_o_tims):
    gui.keyDown('shift')
    for i in range(num_o_tims):
        gui.press('tab')
    gui.keyUp('shift')
def save():
    gui.keyDown('ctrl')
    gui.press('s')
    gui.keyUp('ctrl')
def new_tab():
    gui.keyDown('ctrl')
    gui.press('t')
    gui.keyUp('ctrl')
def scroll_up():
    gui.scroll(100)
def scroll_down():
    gui.scroll(-100)
