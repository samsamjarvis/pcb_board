from flask import Flask,render_template
from flask_socketio import SocketIO
import threading 
import serial
import time

'''
for windows use COM3 instead of ttyUSB0
baud rate can be adjusted based on system needs.
for higher speed use 115200 with matching serial monitor setting 
'''

ser = serial.Serial('/dev/ttyUSB0',9600)

app = Flask(__name__)

socket = SocketIO(app)

@app.route('/')
def index():
    return render_template('index.html')

def read_searial():
    while True:
        
        try:
            if ser.in_waiting:
                temp = ser.readline().decode().strip()
                print(f'Temp:{temp}')

            socket.emit('Temprature',{'value':temp})

        except :
        
            time.sleep(1)

            threading.Thread(target=read_searial,daemon=True).start()


if __name__ == '__main__':
    socket.run(app,host='0.0.0.0',port=5000)