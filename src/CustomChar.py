from machine import Pin
from gpio_lcd import GpioLcd
import utime

#Configure the Gpio pin of the Raspberry pi pico
lcd = GpioLcd(rs_pin = Pin(11),
              enable_pin = Pin(10),
              d4_pin = Pin(18),
              d5_pin = Pin(19),
              d6_pin = Pin(20),
              d7_pin = Pin(21),
              num_lines = 2, num_columns = 16)
#print the string on the display
# led = Pin('LED',0)
# led.toggle()
# lcd.clear()
# lcd.putstr('Hacker007')

name = "Hacke*"

heart   =  bytearray([0x00, 0x0A, 0x1F, 0x1F, 0X1F, 0X0E, 0x04, 0x00])
smile   =  bytearray([0x00, 0x00, 0x0A, 0x00, 0X00, 0X11, 0x0E, 0x00])
frownie =  bytearray([0x00, 0x00, 0x0A, 0x00, 0X00, 0X00, 0x0E, 0x11])
armsUp  =  bytearray([0x04, 0x0A, 0x04, 0x15, 0X0E, 0X04, 0x04, 0x0A])
armsDown = bytearray([0x04, 0x0A, 0x04, 0x04, 0X0E, 0X15, 0x04, 0x0A])

lcd.custom_char(0, smile)
lcd.custom_char(1, frownie)
# lcd.putchar(chr(0))


while True:
    for i in range(0,16-len(name)):
        lcd.clear()
        lcd.move_to(i, 0)
        lcd.putstr(name+chr(0))
        utime.sleep(0.2)
    utime.sleep(0.001)
    for j in range(15-len(name),-1,-1):
        lcd.clear()
        lcd.move_to(j, 1)
        lcd.putstr(name+chr(1))
        utime.sleep(0.2)
    utime.sleep(0.001)





