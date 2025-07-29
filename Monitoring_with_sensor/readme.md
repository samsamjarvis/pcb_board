# Arduino LM35 Temperature Monitor (Async Python + JSON Logger)

This project reads ambient temperature using an LM35 sensor connected to an Arduino board. It communicates with a Python script using `serial_asyncio`, displays temperature in real-time, and logs data into a JSON file every hour.

---

## Requirements

### Arduino
- Arduino UNO or compatible board
- LM35 Temperature Sensor
- Wiring:
  - VCC → 5V
  - GND → GND
  - OUT → A0

### Python (Host Side)
- Python 3.8+
- Required packages:
  ```bash
  pip install pyserial serial_asyncio