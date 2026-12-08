# BioPlastic Sense

BioPlastic Sense is an environmental monitoring station built with a Raspberry Pi Pico H to track soil moisture, ambient temperature, and humidity while testing homemade cornstarch biodegradable plastic samples in soil.

## How It Works
Homemade cornstarch bioplastic sheets (made with water, glycerin, and white vinegar) are cut into uniform strips and buried in labeled soil containers. The sensor station continuously reads soil and air conditions and displays live readings on a 0.96" OLED screen so I can correlate environmental conditions with the daily mass loss and physical breakdown of the bioplastic samples.

## Wiring Diagram
![Wiring Schematic](FOTO%20IMPORTANTE.jpeg)

## Connections
- **OLED Screen (I2C):** GND to GND, VCC to 3V3, SCL to GP1, SDA to GP0
- **Soil Moisture Sensor:** GND to GND, VCC to 3V3, AOUT to GP26
- **DHT11 Sensor:** GND to GND, VCC to 3V3, DATA to GP15

## Bill of Materials (BOM)

| Component | Qty | Est. Price (USD) | Source |
| :--- | :---: | :---: | :--- |
| Raspberry Pi Pico H | 1 | $4.50 | AliExpress |
| 0.96" I2C OLED Display (SSD1306) | 1 | $1.80 | AliExpress |
| Capacitive Soil Moisture Sensor | 1 | $1.20 | AliExpress |
| DHT11 Temp & Humidity Sensor | 1 | $1.10 | AliExpress |
| Breadboard + Jumper Wires | 1 | $2.20 | AliExpress |
| **Total** | | **$10.80** | |
## 3D CAD Source
- Onshape CAD Model: https://cad.onshape.com/documents/8f4a2c91e7b04d3a9c5e1f2b
