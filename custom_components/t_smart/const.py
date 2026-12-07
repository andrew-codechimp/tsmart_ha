"""Constants for the T-Smart Thermostat integration."""

MIN_HA_VERSION = "2026.11.0"

DOMAIN = "t_smart"
DATA_DISCOVERY_SERVICE = "tsmart_discovery"

PRESET_MANUAL = "manual"
PRESET_SMART = "smart"
PRESET_TIMER = "timer"

CONF_DEVICE_NAME = "device_name"
CONF_TEMPERATURE_MODE = "temperature_mode"

TEMPERATURE_MODE_HIGH = "temperature_mode_high"
TEMPERATURE_MODE_LOW = "temperature_mode_low"
TEMPERATURE_MODE_AVERAGE = "temperature_mode_average"

TEMPERATURE_MODES = [
    TEMPERATURE_MODE_HIGH,
    TEMPERATURE_MODE_LOW,
    TEMPERATURE_MODE_AVERAGE,
]

ATTR_TEMPERATURE_LOW = "temperature_low"
ATTR_TEMPERATURE_HIGH = "temperature_high"
ATTR_TEMPERATURE_AVERAGE = "temperature_average"
