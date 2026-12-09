<!-- ha-marketplace:exclude-start -->
# Tesla T-Smart thermostat Home Assistant integration

[![GitHub Activity][commits-shield]][commits]
[![Downloads][download-latest-shield]]()
[![Installs][marketplace-installs-shield]][marketplace-install]
[![marketplace][marketplacebadge]][marketplace]
[![License][license-shield]](LICENSE)

<!-- ha-marketplace:exclude-end -->
This integration supports Tesla T-Smart and other branded water heaters made by EUROICC.

The integration provides a climate control with preset modes, current temperature sensor, a binary sensor for the relay, and a restart button.

Error and warning binary problem sensors (on when there's a problem) with attributes for error/warning codes are also provided for diagnostic purposes.

An anti-legionella diagnostic sensor shows when the automatic anti-legionella cycle is running. Anti-legionella cannot be disabled; it runs on the device automatically when your water temperature has not been sufficient to kill the bacteria, provided the T-Smart is not off.

Additional binary sensors for each error and warning are available but disabled by default.

A synchronise time button is available if you use the inbuilt schedules and the time of the device drifts, but you do not have your thermostat internet facing to time sync automatically. This is disabled by default.

A smart mode state diagnostic sensor and a reset smart mode button are available if you use the T-Smart inbuilt smart mode. These are disabled by default.

This project is not endorsed by, directly affiliated with, maintained, authorized, or sponsored by Tesla UK Limited or EUROICC.

_Please ⭐ this repo on [GitHub][repository] if you find it useful_

_If you want to show your support please_

[!["Buy Me A Coffee"](https://www.buymeacoffee.com/assets/img/custom_images/yellow_img.png)](https://www.buymeacoffee.com/codechimp)

<!-- ha-marketplace:exclude-start -->
## Installation

[![Open your Home Assistant instance and open a repository in the Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=andrew-codechimp&repository=tsmart_ha&category=Integration)

In the HA UI go to "Integrations" click "+" and search for "T-Smart Thermostat".

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=t_smart)

If you are moving from the pdw-mb version you should uninstall it first and remove the repository from Marketplace to avoid issues.

<!-- ha-marketplace:exclude-end -->
## Adding thermostats

⚠️ If your T-Smart thermostat is on a different network (VLAN) you must have a static IP address. It is recommended to have it static if possible anyway to avoid having to restart the integration when it changes.

When adding a new T-Smart Thermostat the integration will attempt to discover new thermostats on your network, or prompt for an IP address if none are found.

By default the integration takes the high thermostat reading to match the display and app. This can be changed by going into settings, configuring the thermostat and choosing a different temperature mode.

## Screenshots

![Device](https://raw.githubusercontent.com/andrew-codechimp/tsmart_ha/main/images/screenshot-device.png "Device")

![Thermostat](https://raw.githubusercontent.com/andrew-codechimp/tsmart_ha/main/images/screenshot-thermostat.png "Thermostat")

## Compatible devices

This integration works with all EUROICC water heaters.

- T-Smart
- Style boiler
- Ting-Inox
- SELFA Smart Heater
- EST
- WUG MB
- DINAK
- Hottech GR Smart
- Smart Coballes
- Logitex
- Termorad Smart
- Smart Bandini

## Acknowlgements
Thanks to pdw-mb for the [original](https://github.com/pdw-mb/tsmart_ha) version of this which is no longer maintained.

<!---->

[repository]: https://github.com/andrew-codechimp/tsmart_ha
[download-latest-shield]: https://img.shields.io/github/downloads/andrew-codechimp/tsmart_ha/latest/total?style=for-the-badge
[commits-shield]: https://img.shields.io/github/commit-activity/y/andrew-codechimp/tsmart_ha.svg?style=for-the-badge
[commits]: https://github.com/andrew-codechimp/tsmart_ha/commits/main
[license-shield]: https://img.shields.io/github/license/andrew-codechimp/tsmart_ha.svg?style=for-the-badge
[marketplace]: https://home-assistant.io/integrations/marketplace
[marketplacebadge]: https://img.shields.io/badge/Marketplace-Default-41BDF5.svg?style=for-the-badge
[marketplace-installs-shield]: https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fanalytics.home-assistant.io%2Fcustom_integrations.json&query=%24.t_smart.total&style=for-the-badge&label=Marketplace%20installs
[marketplace-install]: https://my.home-assistant.io/redirect/marketplace_repository/?owner=andrew-codechimp&repository=t_smart&category=integration
