from machine import Pin, ADC, I2C
import time
import dht
import ssd1306

dht_sensor = dht.DHT11(Pin(15))
soil_adc = ADC(Pin(26))

i2c = I2C(0, scl=Pin(1), sda=Pin(0))
oled = ssd1306.SSD1306_I2C(128, 64, i2c)

DRY_VALUE = 52000
WET_VALUE = 21000

def get_soil_percent(raw):
    pct = int((DRY_VALUE - raw) * 100 / (DRY_VALUE - WET_VALUE))
    return max(0, min(100, pct))

while True:
    try:
        dht_sensor.measure()
        temp = dht_sensor.temperature()
        hum = dht_sensor.humidity()
        soil_pct = get_soil_percent(soil_adc.read_u16())

        oled.fill(0)
        oled.text("BioPlastic Sense", 0, 0)
        oled.text("Temp: {} C".format(temp), 0, 18)
        oled.text("Air Hum: {}%".format(hum), 0, 32)
        oled.text("Soil Moist: {}%".format(soil_pct), 0, 46)
        oled.show()
    except Exception as e:
        oled.fill(0)
        oled.text("Sensor error", 0, 25)
        oled.show()

    time.sleep(2)
