#!/usr/bin/env python3
#############################################################################
# Filename    : Joystick.py
# Description : Read Joystick state
# Author      : www.freenove.com
# modification: 2020/03/09
########################################################################
import RPi.GPIO as GPIO
import time
from ADCDevice import *
Scale = 0.8
Z_Pin = 12      # define Z_Pin
tol = 2
Deadzone = 5
adc = ADCDevice() # Define an ADCDevice class object

Pos_x = int(input("Starter x location: "))
Pos_y = int(input("Starter y location: "))

Target_X = int(input("Give target X location: "))
Target_Y = int(input("Give target y location: "))

def setup():
    global adc
    if(adc.detectI2C(0x48)): # Detect the pcf8591.
        adc = PCF8591()
    elif(adc.detectI2C(0x4b)): # Detect the ads7830
        adc = ADS7830()
    else:
        print("No correct I2C address found, \n"
        "Please use command 'i2cdetect -y 1' to check the I2C address! \n"
        "Program Exit. \n");
        exit(-1)
    GPIO.setmode(GPIO.BOARD)        
    GPIO.setup(Z_Pin,GPIO.IN,GPIO.PUD_UP)   # set Z_Pin to pull-up mode
def loop():
    while True:     
        val_Z = GPIO.input(Z_Pin)       # read digital value of axis Z
        val_Y = adc.analogRead(0)           # read analog value of axis X and Y
        val_X = adc.analogRead(1)
        dx = val_X - 128
        dy = val_Y - 124
        if abs(dx) < Deadzone:
            dx = 0
        if abs(dy) < Deadzone:
            dy = 0
        #print ('value_X: %d ,\tvlue_Y: %d ,\tvalue_Z: %d'%(val_X,val_Y,val_Z))
        #print(dx)
        #print(dy)
        nx = (dx/127)*Scale
        ny = (dy/127)*Scale
        print (nx, ny)
        global Pos_x 
        Pos_x = Pos_x + nx
        global Pos_y
        Pos_y = Pos_y + ny
        print(Pos_x,Pos_y)
        global Target_X
        global Target_Y
        global tol
        d = (Target_X - Pos_x)**2 + (Target_Y - Pos_y)**2 
        if d <= (tol**2):
            print("Target reached")
            destroy()
        else:
            print ("not close")
            
        time.sleep(0.2)

def destroy():
    adc.close()
    GPIO.cleanup()
    
if __name__ == '__main__':
    print ('Program is starting ... ') # Program entrance
    setup()
    try:
        loop()
    except KeyboardInterrupt: # Press ctrl-c to end the program.
        destroy()