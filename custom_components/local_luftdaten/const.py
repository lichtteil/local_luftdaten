from datetime import timedelta

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.const import (
    EntityCategory,
    PERCENTAGE,
    UnitOfPressure,
    UnitOfSoundPressure,
    SIGNAL_STRENGTH_DECIBELS_MILLIWATT,
    UnitOfTemperature,
)

try:
    from homeassistant.const import UnitOfDensity, UnitOfRatio

    UNIT_MICROGRAMS_PER_CUBIC_METER = UnitOfDensity.MICROGRAMS_PER_CUBIC_METER
    UNIT_PARTS_PER_MILLION = UnitOfRatio.PARTS_PER_MILLION
except ImportError:
    # HA < 2026.7 has no UnitOfDensity/UnitOfRatio. The plain constants carry
    # the same values there and only became deprecated once the enums landed;
    # drop this branch once HA 2026.7 is the oldest supported release.
    from homeassistant.const import (
        CONCENTRATION_MICROGRAMS_PER_CUBIC_METER as UNIT_MICROGRAMS_PER_CUBIC_METER,
        CONCENTRATION_PARTS_PER_MILLION as UNIT_PARTS_PER_MILLION,
    )

UNIT_PARTICLES_PER_CUBIC_CENTIMETER = '#/cm³'
# HA < 2025.10 has no PM4 device class; PM25 is the closest fallback there.
DEVICE_CLASS_PM4 = getattr(SensorDeviceClass, 'PM4', SensorDeviceClass.PM25)

DOMAIN = "local_luftdaten"

DEFAULT_NAME = 'Luftdaten Sensor'
DEFAULT_RESOURCE = 'http://{}/data.json'
DEFAULT_VERIFY_SSL = True
DEFAULT_SCAN_INTERVAL = timedelta(minutes=3)

# Sensors
SENSOR_BME280_HUMIDITY = 'BME280_humidity'
SENSOR_BME280_PRESSURE = 'BME280_pressure'
SENSOR_BME280_TEMPERATURE = 'BME280_temperature'
SENSOR_BMP_PRESSURE = 'BMP_pressure'
SENSOR_BMP_TEMPERATURE = 'BMP_temperature'
SENSOR_BMP280_PRESSURE = 'BMP280_pressure'
SENSOR_BMP280_TEMPERATURE = 'BMP280_temperature'
SENSOR_DNMS_NOISE_LAEQ = 'DNMS_noise_LAeq'
SENSOR_DNMS_NOISE_LA_MIN = 'DNMS_noise_LA_min'
SENSOR_DNMS_NOISE_LA_MAX = 'DNMS_noise_LA_max'
SENSOR_DS18B20_TEMPERATURE = 'DS18B20_temperature'
SENSOR_HECA_HUMIDITY = 'HECA_humidity'
SENSOR_HECA_TEMPERATURE = 'HECA_temperature'
SENSOR_HPM_P1 = 'HPM_P1'
SENSOR_HPM_P2 = 'HPM_P2'
SENSOR_HTU21D_HUMIDITY = 'HTU21D_humidity'
SENSOR_HTU21D_TEMPERATURE = 'HTU21D_temperature'
SENSOR_HUMIDITY = 'humidity'
SENSOR_PM1 = 'SDS_P1'
SENSOR_PM2 = 'SDS_P2'
SENSOR_PMS_P0 = 'PMS_P0'
SENSOR_PMS_P1 = 'PMS_P1'
SENSOR_PMS_P2 = 'PMS_P2'
SENSOR_RADSENS_RADIATION_STATIC = 'RadSens_radiation_static'
SENSOR_SCD30_CO2 = 'SCD30_co2_ppm'
SENSOR_SCD30_HUMIDITY = 'SCD30_humidity'
SENSOR_SCD30_TEMPERATURE = 'SCD30_temperature'
SENSOR_SHT3X_HUMIDITY = 'SHT3X_humidity'
SENSOR_SHT3X_TEMPERATURE = 'SHT3X_temperature'
SENSOR_SPS30_P0 = 'SPS30_P0'
SENSOR_SPS30_P1 = 'SPS30_P1'
SENSOR_SPS30_P2 = 'SPS30_P2'
SENSOR_SPS30_P4 = 'SPS30_P4'
SENSOR_SPS30_N05 = 'SPS30_N05'
SENSOR_SPS30_N1 = 'SPS30_N1'
SENSOR_SPS30_N25 = 'SPS30_N25'
SENSOR_SPS30_N4 = 'SPS30_N4'
SENSOR_SPS30_N10 = 'SPS30_N10'
SENSOR_SPS30_TS = 'SPS30_TS'
SENSOR_SEN5X_P0 = 'SEN5X_P0'
SENSOR_SEN5X_P1 = 'SEN5X_P1'
SENSOR_SEN5X_P2 = 'SEN5X_P2'
SENSOR_SEN5X_P4 = 'SEN5X_P4'
SENSOR_SEN5X_NOX = 'SEN5X_NOX'
SENSOR_SEN5X_VOC = 'SEN5X_VOC'
SENSOR_TEMPERATURE = 'temperature'
SENSOR_WIFI_SIGNAL = 'signal'

SENSOR_DESCRIPTIONS = {
    SENSOR_BME280_HUMIDITY: SensorEntityDescription(
        device_class=SensorDeviceClass.HUMIDITY,
        key=SENSOR_BME280_HUMIDITY,
        name='Humidity',
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_BME280_PRESSURE: SensorEntityDescription(
        device_class=SensorDeviceClass.PRESSURE,
        key=SENSOR_BME280_PRESSURE,
        name='Pressure',
        native_unit_of_measurement=UnitOfPressure.PA,
        suggested_unit_of_measurement=UnitOfPressure.HPA,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_BME280_TEMPERATURE: SensorEntityDescription(
        device_class=SensorDeviceClass.TEMPERATURE,
        key=SENSOR_BME280_TEMPERATURE,
        name='Temperature',
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_BMP_PRESSURE: SensorEntityDescription(
        device_class=SensorDeviceClass.PRESSURE,
        key=SENSOR_BMP_PRESSURE,
        name='Pressure',
        native_unit_of_measurement=UnitOfPressure.PA,
        suggested_unit_of_measurement=UnitOfPressure.HPA,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_BMP_TEMPERATURE: SensorEntityDescription(
        device_class=SensorDeviceClass.TEMPERATURE,
        key=SENSOR_BMP_TEMPERATURE,
        name='Temperature',
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_BMP280_TEMPERATURE: SensorEntityDescription(
        device_class=SensorDeviceClass.TEMPERATURE,
        key=SENSOR_BMP280_TEMPERATURE,
        name='Temperature',
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_BMP280_PRESSURE: SensorEntityDescription(
        device_class=SensorDeviceClass.PRESSURE,
        key=SENSOR_BMP280_PRESSURE,
        name='Pressure',
        native_unit_of_measurement=UnitOfPressure.PA,
        suggested_unit_of_measurement=UnitOfPressure.HPA,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_DNMS_NOISE_LAEQ: SensorEntityDescription(
        device_class=SensorDeviceClass.SOUND_PRESSURE,
        key=SENSOR_DNMS_NOISE_LAEQ,
        name='Noise LAeq',
        native_unit_of_measurement=UnitOfSoundPressure.WEIGHTED_DECIBEL_A,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_DNMS_NOISE_LA_MIN: SensorEntityDescription(
        device_class=SensorDeviceClass.SOUND_PRESSURE,
        key=SENSOR_DNMS_NOISE_LA_MIN,
        name='Noise LA min',
        native_unit_of_measurement=UnitOfSoundPressure.WEIGHTED_DECIBEL_A,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_DNMS_NOISE_LA_MAX: SensorEntityDescription(
        device_class=SensorDeviceClass.SOUND_PRESSURE,
        key=SENSOR_DNMS_NOISE_LA_MAX,
        name='Noise LA max',
        native_unit_of_measurement=UnitOfSoundPressure.WEIGHTED_DECIBEL_A,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_DS18B20_TEMPERATURE: SensorEntityDescription(
        device_class=SensorDeviceClass.TEMPERATURE,
        key=SENSOR_DS18B20_TEMPERATURE,
        name='Temperature',
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_HECA_HUMIDITY: SensorEntityDescription(
        device_class=SensorDeviceClass.HUMIDITY,
        key=SENSOR_HECA_HUMIDITY,
        name='Humidity',
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_HECA_TEMPERATURE: SensorEntityDescription(
        device_class=SensorDeviceClass.TEMPERATURE,
        key=SENSOR_HECA_TEMPERATURE,
        name='Temperature',
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_HPM_P1: SensorEntityDescription(
        device_class=SensorDeviceClass.PM10,
        key=SENSOR_HPM_P1,
        name='PM10',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_HPM_P2: SensorEntityDescription(
        device_class=SensorDeviceClass.PM25,
        key=SENSOR_HPM_P2,
        name='PM2.5',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_HTU21D_HUMIDITY: SensorEntityDescription(
        device_class=SensorDeviceClass.HUMIDITY,
        key=SENSOR_HTU21D_HUMIDITY,
        name='Humidity',
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_HTU21D_TEMPERATURE: SensorEntityDescription(
        device_class=SensorDeviceClass.TEMPERATURE,
        key=SENSOR_HTU21D_TEMPERATURE,
        name='Temperature',
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_HUMIDITY: SensorEntityDescription(
        device_class=SensorDeviceClass.HUMIDITY,
        key=SENSOR_HUMIDITY,
        name='Humidity',
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_PM1: SensorEntityDescription(
        device_class=SensorDeviceClass.PM10,
        key=SENSOR_PM1,
        name='PM10',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_PM2: SensorEntityDescription(
        device_class=SensorDeviceClass.PM25,
        key=SENSOR_PM2,
        name='PM2.5',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_PMS_P0: SensorEntityDescription(
        device_class=SensorDeviceClass.PM1,
        key=SENSOR_PMS_P0,
        name='PM1',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_PMS_P1: SensorEntityDescription(
        device_class=SensorDeviceClass.PM10,
        key=SENSOR_PMS_P1,
        name='PM10',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_PMS_P2: SensorEntityDescription(
        device_class=SensorDeviceClass.PM25,
        key=SENSOR_PMS_P2,
        name='PM2.5',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_RADSENS_RADIATION_STATIC: SensorEntityDescription(
        # No radiation device class in HA; RadSens reports μR/h averaged over 500 s
        icon='mdi:radioactive',
        key=SENSOR_RADSENS_RADIATION_STATIC,
        name='Radiation',
        native_unit_of_measurement='μR/h',
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SCD30_CO2: SensorEntityDescription(
        device_class=SensorDeviceClass.CO2,
        key=SENSOR_SCD30_CO2,
        name='CO2',
        native_unit_of_measurement=UNIT_PARTS_PER_MILLION,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SCD30_HUMIDITY: SensorEntityDescription(
        device_class=SensorDeviceClass.HUMIDITY,
        key=SENSOR_SCD30_HUMIDITY,
        name='Humidity',
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SCD30_TEMPERATURE: SensorEntityDescription(
        device_class=SensorDeviceClass.TEMPERATURE,
        key=SENSOR_SCD30_TEMPERATURE,
        name='Temperature',
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SHT3X_HUMIDITY: SensorEntityDescription(
        device_class=SensorDeviceClass.HUMIDITY,
        key=SENSOR_SHT3X_HUMIDITY,
        name='Humidity',
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SHT3X_TEMPERATURE: SensorEntityDescription(
        device_class=SensorDeviceClass.TEMPERATURE,
        key=SENSOR_SHT3X_TEMPERATURE,
        name='Temperature',
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SPS30_P0: SensorEntityDescription(
        device_class=SensorDeviceClass.PM1,
        key=SENSOR_SPS30_P0,
        name='PM1',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SPS30_P1: SensorEntityDescription(
        device_class=SensorDeviceClass.PM10,
        key=SENSOR_SPS30_P1,
        name='PM10',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SPS30_P2: SensorEntityDescription(
        device_class=SensorDeviceClass.PM25,
        key=SENSOR_SPS30_P2,
        name='PM2.5',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SPS30_P4: SensorEntityDescription(
        device_class=DEVICE_CLASS_PM4,
        key=SENSOR_SPS30_P4,
        name='PM4',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    # No particle count device class in HA. Counts are cumulative: each value
    # includes all smaller sizes (e.g. PM1 count includes PM0.5 count).
    SENSOR_SPS30_N05: SensorEntityDescription(
        icon='mdi:counter',
        key=SENSOR_SPS30_N05,
        name='PM0.5 count',
        native_unit_of_measurement=UNIT_PARTICLES_PER_CUBIC_CENTIMETER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SPS30_N1: SensorEntityDescription(
        icon='mdi:counter',
        key=SENSOR_SPS30_N1,
        name='PM1 count',
        native_unit_of_measurement=UNIT_PARTICLES_PER_CUBIC_CENTIMETER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SPS30_N25: SensorEntityDescription(
        icon='mdi:counter',
        key=SENSOR_SPS30_N25,
        name='PM2.5 count',
        native_unit_of_measurement=UNIT_PARTICLES_PER_CUBIC_CENTIMETER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SPS30_N4: SensorEntityDescription(
        icon='mdi:counter',
        key=SENSOR_SPS30_N4,
        name='PM4 count',
        native_unit_of_measurement=UNIT_PARTICLES_PER_CUBIC_CENTIMETER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SPS30_N10: SensorEntityDescription(
        icon='mdi:counter',
        key=SENSOR_SPS30_N10,
        name='PM10 count',
        native_unit_of_measurement=UNIT_PARTICLES_PER_CUBIC_CENTIMETER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SPS30_TS: SensorEntityDescription(
        # No device class: SensorDeviceClass.DISTANCE does not fit a particle size
        icon='mdi:ruler',
        key=SENSOR_SPS30_TS,
        name='Typical particle size',
        native_unit_of_measurement='μm',
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SEN5X_P0: SensorEntityDescription(
        device_class=SensorDeviceClass.PM1,
        key=SENSOR_SEN5X_P0,
        name='PM1',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SEN5X_P1: SensorEntityDescription(
        device_class=SensorDeviceClass.PM10,
        key=SENSOR_SEN5X_P1,
        name='PM10',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SEN5X_P2: SensorEntityDescription(
        device_class=SensorDeviceClass.PM25,
        key=SENSOR_SEN5X_P2,
        name='PM2.5',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SEN5X_P4: SensorEntityDescription(
        device_class=DEVICE_CLASS_PM4,
        key=SENSOR_SEN5X_P4,
        name='PM4',
        native_unit_of_measurement=UNIT_MICROGRAMS_PER_CUBIC_METER,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SEN5X_NOX: SensorEntityDescription(
        device_class=SensorDeviceClass.AQI,
        # SensorDeviceClass.NOX_INDEX is not supported
        # SensorDeviceClass.NITROGEN_MONOXIDE and .NITROGEN_DIOXIDE are supported, but require a unit of ug/m3 which is not appropriate for a unitless index
        key=SENSOR_SEN5X_NOX,
        name='NOX',
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_SEN5X_VOC: SensorEntityDescription(
        device_class=SensorDeviceClass.AQI, 
        # SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS_INDEX is not supported
        # SensorDeviceClass.VOLATILE_ORGANIC_COMPOUNDS is supported, but requires a unit of ug/m3 which is not appropriate for a unitless index
        key=SENSOR_SEN5X_VOC,
        name='VOC',
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_TEMPERATURE: SensorEntityDescription(
        device_class=SensorDeviceClass.TEMPERATURE,
        key=SENSOR_TEMPERATURE,
        name='Temperature',
        native_unit_of_measurement=UnitOfTemperature.CELSIUS,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SENSOR_WIFI_SIGNAL: SensorEntityDescription(
        device_class=SensorDeviceClass.SIGNAL_STRENGTH,
        key=SENSOR_WIFI_SIGNAL,
        name='WiFi signal',
        native_unit_of_measurement=SIGNAL_STRENGTH_DECIBELS_MILLIWATT,
        state_class=SensorStateClass.MEASUREMENT,
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
}
