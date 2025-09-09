import time
import os

default_sleep_time = 1
menu_post_sleep_time = 0.2

def sleep(sleep_time = default_sleep_time):
    time.sleep(sleep_time)

def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_text(text, newline = True, post_sleep_time = default_sleep_time, speed = 0.01):
    for char in text:
        print(char, end='', flush=True)
        sleep(speed)
    if newline:
        print("")
    sleep(post_sleep_time)