import asyncio
import serial_asyncio
import json
from datetime import datetime


'''
asyncio ----> for make while true in your program when you want do all of task in this loop or measurement.
json ----> use for API or save data on json file .
serial_asyncio ----> use for serial or py_serial port in asyncio .
datatime ----> use for measurement of time .


this program read temperature from arduino with LM35 sensor when the connect to arduino and arduino connect 
to your pc with serial port 


'''


class SerialReader(asyncio.Protocol):
    def __init__(self):
        self.buffer = b""
        self.last_temp = None

    def connection_made(self, transport):
        self.transport = transport
        print("connected to arduino")

    def data_received(self, data):
        self.buffer += data
        if b'\n' in self.buffer:
            lines = self.buffer.split(b'\n')
            for line in lines[:-1]:
                decoded = line.decode('utf-8').strip()
                self.last_temp = decoded
                print(f"temperature: {decoded} C")
            self.buffer = lines[-1] 
            '''save data with out complete'''

    def connection_lost(self, exc):

        print("connection lost")
        asyncio.get_event_loop().stop()

async def save_periodically(reader: SerialReader):
    while True:
        if reader.last_temp:
            data = {
                "time": datetime.now().isoformat(),
                "temperature": reader.last_temp
            }
            with open("data.json", "a") as f:
                f.write(json.dumps(data) + "\n")
            print("saved temperature to data.json")
        
        ''' 1h = 3600s '''
        await asyncio.sleep(3600) 

async def main():
    reader = SerialReader()
    loop = asyncio.get_running_loop()
    
    #for windows you should use '/dev/COM3'
    await serial_asyncio.create_serial_connection(
        loop, lambda: reader, '/dev/ttyUSB0', baudrate=9600
    )
    #make alive program
    await asyncio.gather(
        asyncio.Future(),  
        save_periodically(reader)
    )






if __name__ == '__main__':
    
    ''' this part for run program . '''

    asyncio.run(main())

