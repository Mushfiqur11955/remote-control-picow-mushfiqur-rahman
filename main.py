# Name: Mushfiqur Rahman
# Student Id. amk1020635

import network
import socket
import time
from machine import Pin, PWM

# WiFi
SSID = "Raahim2.4Ghz"
PASSWORD = "Raahim2555"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(SSID, PASSWORD)

while not wifi.isconnected():
    time.sleep(1)

print("Connected")
print("IP:", wifi.ifconfig()[0])

# Motors
e1 = PWM(Pin(28))
m1 = Pin(27, Pin.OUT)

e2 = PWM(Pin(26))
m2 = Pin(22, Pin.OUT)

e1.freq(1000)
e2.freq(1000)

speed = 32768

def forward():
    m1.value(1)
    m2.value(1)
    e1.duty_u16(speed)
    e2.duty_u16(speed)

def backward():
    m1.value(0)
    m2.value(0)
    e1.duty_u16(speed)
    e2.duty_u16(speed)

def left():
    m1.value(0)
    m2.value(1)
    e1.duty_u16(speed)
    e2.duty_u16(speed)

def right():
    m1.value(1)
    m2.value(0)
    e1.duty_u16(speed)
    e2.duty_u16(speed)

def stop():
    e1.duty_u16(0)
    e2.duty_u16(0)

# Web page
page = """
<h2>FoCar Remote Control</h2>
<a href="/forward">Forward</a><br><br>
<a href="/backward">Backward</a><br><br>
<a href="/left">Left</a><br><br>
<a href="/right">Right</a><br><br>
<a href="/stop">Stop</a><br><br>
<a href="/route">Automatic Route</a>
"""

# HTTP server
server = socket.socket()
server.bind(("0.0.0.0", 80))
server.listen(1)

print("Open the IP address in your browser")

while True:
    conn, addr = server.accept()
    request = conn.recv(1024)

    if b"/forward" in request:
        forward()
    elif b"/backward" in request:
        backward()
    elif b"/left" in request:
        left()
    elif b"/right" in request:
        right()
    elif b"/stop" in request:
        stop()
    elif b"/route" in request:
        for i in range(4):
            forward()
            time.sleep(1)
            stop()
            right()
            time.sleep(0.5)
            stop()

    response = "HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n" + page
    conn.send(response.encode())
    conn.close()
