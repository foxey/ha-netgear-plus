# Copyright 2026 Christian Karrié, Michiel Fokke, and contributors.
# SPDX-License-Identifier: Apache-2.0.
"""Number Sensors for Netgear routers."""

from __future__ import annotations

import logging
from collections import OrderedDict
from typing import TYPE_CHECKING

from homeassistant.components.sensor.const import (
    SensorDeviceClass,
    SensorStateClass,
)

if TYPE_CHECKING:
    from custom_components.netgear_plus import NetgearSwitchConfigEntry
from homeassistant.const import (
    UnitOfDataRate,
    UnitOfElectricCurrent,
    UnitOfElectricPotential,
    UnitOfInformation,
    UnitOfPower,
    UnitOfTemperature,
    UnitOfTime,
)

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant
from homeassistant.const import EntityCategory

if TYPE_CHECKING:
    from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .netgear_entities import NetgearRouterSensorEntity, NetgearSensorEntityDescription

_LOGGER = logging.getLogger(__name__)


DEVICE_SENSOR_TYPES = [
    NetgearSensorEntityDescription(
        key="switch_ip",
        name="IP Address",
        entity_category=EntityCategory.DIAGNOSTIC,
        native_unit_of_measurement=None,
        device_class=None,
        icon="mdi:switch",
    ),
    NetgearSensorEntityDescription(
        key="switch_name",
        name="Switch Name",
        entity_category=EntityCategory.DIAGNOSTIC,
        native_unit_of_measurement=None,
        device_class=None,
        icon="mdi:text",
    ),
    NetgearSensorEntityDescription(
        key="switch_bootloader",
        name="Switch Bootlader",
        entity_category=EntityCategory.DIAGNOSTIC,
        native_unit_of_measurement=None,
        device_class=None,
        icon="mdi:text",
    ),
    NetgearSensorEntityDescription(
        key="switch_firmware",
        name="Switch Firmware",
        entity_category=EntityCategory.DIAGNOSTIC,
        native_unit_of_measurement=None,
        device_class=None,
        icon="mdi:text",
    ),
    NetgearSensorEntityDescription(
        key="switch_serial_number",
        name="Switch Serial Number",
        entity_category=EntityCategory.DIAGNOSTIC,
        native_unit_of_measurement=None,
        device_class=None,
        icon="mdi:text",
    ),
    NetgearSensorEntityDescription(
        key="response_time_s",
        name="Response Time (seconds)",
        entity_category=EntityCategory.DIAGNOSTIC,
        native_unit_of_measurement=UnitOfTime.SECONDS,
        device_class=SensorDeviceClass.DURATION,
        icon="mdi:clock",
    ),
]

PORT_TEMPLATE = OrderedDict(
    {
        "port_{port}_traffic_rx_mbytes": {
            "name": "Port {port} Traffic Received",
            "native_unit_of_measurement": UnitOfInformation.MEGABYTES,
            "device_class": SensorDeviceClass.DATA_SIZE,
            "icon": "mdi:download",
        },
        "port_{port}_traffic_tx_mbytes": {
            "name": "Port {port} Traffic Sent",
            "native_unit_of_measurement": UnitOfInformation.MEGABYTES,
            "device_class": SensorDeviceClass.DATA_SIZE,
            "icon": "mdi:upload",
        },
        "port_{port}_speed_rx_mbytes": {
            "name": "Port {port} Receiving",
            "native_unit_of_measurement": UnitOfDataRate.MEGABYTES_PER_SECOND,
            "device_class": SensorDeviceClass.DATA_RATE,
            "icon": "mdi:download",
        },
        "port_{port}_speed_tx_mbytes": {
            "name": "Port {port} Sending",
            "native_unit_of_measurement": UnitOfDataRate.MEGABYTES_PER_SECOND,
            "device_class": SensorDeviceClass.DATA_RATE,
            "icon": "mdi:upload",
        },
        "port_{port}_speed_io_mbytes": {
            "name": "Port {port} IO",
            "native_unit_of_measurement": UnitOfDataRate.MEGABYTES_PER_SECOND,
            "device_class": SensorDeviceClass.DATA_RATE,
            "icon": "mdi:swap-vertical",
        },
        "port_{port}_sum_rx_mbytes": {
            "name": "Port {port} Total Received",
            "native_unit_of_measurement": UnitOfInformation.MEGABYTES,
            "unit_of_measurement": UnitOfInformation.GIGABYTES,
            "device_class": SensorDeviceClass.DATA_SIZE,
            "icon": "mdi:download",
        },
        "port_{port}_sum_tx_mbytes": {
            "name": "Port {port} Total Sent",
            "native_unit_of_measurement": UnitOfInformation.MEGABYTES,
            "unit_of_measurement": UnitOfInformation.GIGABYTES,
            "device_class": SensorDeviceClass.DATA_SIZE,
            "icon": "mdi:upload",
        },
        "port_{port}_connection_speed": {
            "name": "Port {port} Link Speed",
            "native_unit_of_measurement": UnitOfDataRate.MEGABITS_PER_SECOND,
            "device_class": SensorDeviceClass.DATA_RATE,
            #'icon': "mdi:upload"
        },
    }
)

POE_STATUS_TEMPLATE = OrderedDict(
    {
        "port_{port}_poe_output_power": {
            "name": "Port {port} PoE Output Power",
            "state_class": SensorStateClass.MEASUREMENT,
            "native_unit_of_measurement": UnitOfPower.WATT,
            "device_class": SensorDeviceClass.POWER,
            "icon": "mdi:flash",
        },
        "port_{port}_poe_voltage": {
            "name": "Port {port} PoE Voltage",
            "state_class": SensorStateClass.MEASUREMENT,
            "native_unit_of_measurement": UnitOfElectricPotential.VOLT,
            "device_class": SensorDeviceClass.VOLTAGE,
        },
        "port_{port}_poe_current": {
            "name": "Port {port} PoE Current",
            "state_class": SensorStateClass.MEASUREMENT,
            "native_unit_of_measurement": UnitOfElectricCurrent.MILLIAMPERE,
            "device_class": SensorDeviceClass.CURRENT,
        },
        "port_{port}_poe_temperature": {
            "name": "Port {port} PoE Temperature",
            "state_class": SensorStateClass.MEASUREMENT,
            "native_unit_of_measurement": UnitOfTemperature.CELSIUS,
            "device_class": SensorDeviceClass.TEMPERATURE,
            "entity_category": EntityCategory.DIAGNOSTIC,
        },
        "port_{port}_poe_class": {
            "name": "Port {port} PoE Class",
            "state_class": None,
            "device_class": None,
            "icon": "mdi:numeric",
        },
        "port_{port}_poe_status": {
            "name": "Port {port} PoE Status",
            "state_class": None,
            "device_class": None,
            "icon": "mdi:power-plug",
        },
        "port_{port}_poe_fault": {
            "name": "Port {port} PoE Fault",
            "state_class": None,
            "device_class": None,
            "entity_category": EntityCategory.DIAGNOSTIC,
            "icon": "mdi:alert-circle-outline",
        },
    }
)

AGGREGATED_SENSORS = OrderedDict(
    {
        "sum_port_speed_io": {
            "name": "Switch IO",
            "native_unit_of_measurement": UnitOfDataRate.MEGABYTES_PER_SECOND,
            "device_class": SensorDeviceClass.DATA_RATE,
            #'icon': "mdi:upload"
        },
        "sum_port_traffic_rx": {
            "name": "Switch Traffic Received",
            "native_unit_of_measurement": UnitOfInformation.MEGABYTES,
            "device_class": SensorDeviceClass.DATA_SIZE,
            "icon": "mdi:download",
        },
        "sum_port_traffic_tx": {
            "name": "Switch Traffic Sent",
            "native_unit_of_measurement": UnitOfInformation.MEGABYTES,
            "device_class": SensorDeviceClass.DATA_SIZE,
            "icon": "mdi:upload",
        },
    }
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: NetgearSwitchConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up device tracker for Netgear component."""
    del hass
    gs_switch = entry.runtime_data.gs_switch
    coordinator_switch_infos = entry.runtime_data.coordinator_switch_infos

    # Router entities
    switch_entities = []

    for description in DEVICE_SENSOR_TYPES:
        descr_entity = NetgearRouterSensorEntity(
            coordinator=coordinator_switch_infos,
            switch=gs_switch,
            entity_description=description,
        )
        switch_entities.append(descr_entity)

    if gs_switch.api is None:
        _LOGGER.error("gs_switch.api is None, cannot proceed with setting up sensors.")
        return

    ports_cnt = gs_switch.api.ports
    _LOGGER.info(
        "[sensor.async_setup_entry] setting up Platform.SENSOR for %d Switch Ports",
        ports_cnt,
    )

    entity_descriptions_kwargs = []

    # Adding port sensors
    for i in range(ports_cnt):
        port_nr = i + 1
        for port_sensor_key, port_sensor_data in PORT_TEMPLATE.items():
            entity_descriptions_kwargs.append(
                {
                    "key": port_sensor_key.format(port=port_nr),
                    "name": port_sensor_data["name"].format(port=port_nr),
                    "native_unit_of_measurement": port_sensor_data.get(
                        "native_unit_of_measurement", None
                    ),
                    "unit_of_measurement": port_sensor_data.get(
                        "unit_of_measurement", None
                    ),
                    "device_class": port_sensor_data["device_class"],
                    "icon": port_sensor_data.get("icon"),
                }
            )

    # Adding port sensors for poe status. Not every model reports every
    # value (e.g. GS316EP only reports output power), so skip keys the
    # switch did not return in the first refresh.
    poe_data = coordinator_switch_infos.data
    if gs_switch.api.poe_ports and len(gs_switch.api.poe_ports) > 0:
        for poe_port in gs_switch.api.poe_ports:
            for port_sensor_key, port_sensor_data in POE_STATUS_TEMPLATE.items():
                key = port_sensor_key.format(port=poe_port)
                if poe_data is not None and key not in poe_data:
                    continue
                entity_descriptions_kwargs.append(
                    {
                        "key": key,
                        "name": port_sensor_data["name"].format(port=poe_port),
                        "state_class": port_sensor_data["state_class"],
                        "entity_category": port_sensor_data.get(
                            "entity_category", None
                        ),
                        "native_unit_of_measurement": port_sensor_data.get(
                            "native_unit_of_measurement", None
                        ),
                        "unit_of_measurement": port_sensor_data.get(
                            "unit_of_measurement", None
                        ),
                        "device_class": port_sensor_data["device_class"],
                        "icon": port_sensor_data.get("icon"),
                    }
                )

    # Adding aggregated sensors
    for sensor_key, sensor_data in AGGREGATED_SENSORS.items():
        entity_descriptions_kwargs.append(
            {
                "key": sensor_key,
                "name": sensor_data["name"],
                "native_unit_of_measurement": sensor_data["native_unit_of_measurement"],
                "unit_of_measurement": sensor_data.get("unit_of_measurement", None),
                "device_class": sensor_data["device_class"],
                "icon": sensor_data.get("icon"),
            }
        )

    for description_kwargs in entity_descriptions_kwargs:
        description = NetgearSensorEntityDescription(**description_kwargs)
        port_sensor_entity = NetgearRouterSensorEntity(
            coordinator=coordinator_switch_infos,
            switch=gs_switch,
            entity_description=description,
        )
        switch_entities.append(port_sensor_entity)

    async_add_entities(switch_entities)
    # commented next line, why was it there???
    # coordinator_switch_infos.data is(=) True
