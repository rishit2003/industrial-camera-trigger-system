# UART Communication with Raspberry Pi Pico W and 16x2 LCD Display

import machine
from gpio_lcd import GpioLcd
import utime

# Define UART pins
uart = machine.UART(0, 9600)   
uart.init(9600, bits=8, parity=None, stop=2, tx=12, rx=13, invert = machine.UART.INV_TX | machine.UART.INV_RX) # UART1, GP0 (TX) and GP1 (RX)

#Configure the Gpio pin of the Raspberry pi pico
lcd = GpioLcd(rs_pin = machine.Pin(11),
              enable_pin = machine.Pin(10),
              d4_pin = machine.Pin(18),
              d5_pin = machine.Pin(19),
              d6_pin = machine.Pin(20),
              d7_pin = machine.Pin(21),
              num_lines = 2, num_columns = 16)
NL = "\n"

led = machine.Pin(0,machine.Pin.OUT)

while True:
    # Send data
#     usr_input = input("Send: ")
#     usr_input+=NL
#     inBytes = usr_input.encode()
#     uart.write(inBytes)

    # Receive data
    if uart.any():
        received_data = uart.read()
        print("Received:", received_data.decode())
        lcd.clear()
        lcd.putstr(received_data.decode())
        if received_data == b"LED":
            led.toggle()
