import os
from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.common.by import By
import time
import datetime
from colorama import Fore

def coordTracker():

    try:
        f = open("log.txt", "a")
        now = datetime.datetime.now()
        f.write('\n'+'-'*20+f'COORDINATE LOG {now.day}/{now.month}/{now.year} {now.hour}:{now.minute}:{now.second}'+'-'*20)
        options = Options()
        options.binary_location = r'C:\Program Files\Mozilla Firefox/firefox.exe'
        driver = webdriver.Firefox(executable_path='C:\Automation\Webdrivers/geckodriver.exe', options=options)

        driver.get(f'https://panel.vampirism.co/?remote={os.environ["PANEL_ID"]}#tab_console')
        print("Starting up coord tracker.")
        f.write("\nStarting up coord tracker.")
        time.sleep(3)

        username_box = driver.find_element(By.NAME, 'username').send_keys('staff')
        password_box = driver.find_element(By.NAME, 'password').send_keys(os.environ["PANEL_PASSWORD"])
        login_button = driver.find_element(By.ID, 'loginButton').click()

        time.sleep(10)
        consolebutton = driver.find_element(By.XPATH, '/html/body/div[7]/div[1]/div[2]/a[2]').click()

        coordlist = []
        print("Tracker started.")
        f.write("\nTracker started.")
        while True:
            console = driver.find_element(By.XPATH, '//*[@id="tab_console"]').text
            coordextract = console.split("\n")
            for i in coordextract:
                if 'logged in with entity id' in i and i not in coordlist:
                    usr = i.split('[')
                    now = datetime.datetime.now()
                    print(f'{Fore.GREEN+usr[0]} - {Fore.WHITE+i} - At {now.day}/{now.month}/{now.year} {now.hour}:{now.minute}:{now.second}')
                    f.write(f'\n{usr[0]} - {i} - At {now.day}/{now.month}/{now.year} {now.hour}:{now.minute}:{now.second}')
                    coordlist.append(i)
    except KeyboardInterrupt:
        print("Exiting coord tracker.")
        f.write("\nExiting coord tracker.")
        f.close()
        exit()

if __name__ == "__main__":
    coordTracker()




