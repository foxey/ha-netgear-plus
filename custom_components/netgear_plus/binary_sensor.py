# Copyright 2026 Christian Karrié, Michiel Fokke, and contributors.
# SPDX-License-Identifier: Apache-2.0.
"""HomeAssistant integration for Netgear Switches - Binary Switches definitions."""

from __future__ import annotations

import logging
from collections import OrderedDict
from typing import TYPE_CHECKING

from homeassistant.components.binary_sensor import BinarySensorDeviceClass

from .netgear_entities import (
    NetgearBinarySensorEntityDescription,
    NetgearRouterBinarySensorEntity,
)

if TYPE_CHECKING:
    from homeassistant.core import HomeAssistant
    from homeassistant.helpers.entity_platform import AddEntitiesCallback

    from . import NetgearSwitchConfigEntry

_LOGGER = logging.getLogger(__name__)

PORT_TEMPLATE = OrderedDict(
    {
        "port_{port}_status": {
            "name": "Port {port} Status",
            "device_class": BinarySensorDeviceClass.CONNECTIVITY,
            #'icon': "mdi:upload"
        },
    }
)

POE_STATUS_TEMPLATE = OrderedDict(
    {
        "port_{port}_poe_power_delivered": {
            "name": "Port {port} PoE Power Delivered",
            "device_class": BinarySensorDeviceClass.POWER,
            "icon": "mdi:flash",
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

    ports_cnt = getattr(gs_switch.api, "ports", 0) if gs_switch.api is not None else 0
    _LOGGER.info(
        "[binary_sensor.async_setup_entry] \
setting up Platform.BINARY_SENSOR for %d Switch Ports",
        ports_cnt,
    )
    for i in range(ports_cnt):
        port_nr = i + 1
        for port_sensor_key, port_sensor_data in PORT_TEMPLATE.items():
            value = "off"
            description = NetgearBinarySensorEntityDescription(
                key=port_sensor_key.format(port=port_nr),
                name=port_sensor_data["name"].format(port=port_nr),
                device_class=port_sensor_data["device_class"],
                icon=port_sensor_data.get("icon"),
                value=value,  # type: ignore[valid-type]
            )
            port_status_binarysensor_entity = NetgearRouterBinarySensorEntity(
                coordinator=coordinator_switch_infos,
                switch=gs_switch,
                entity_description=description,
            )
            switch_entities.append(port_status_binarysensor_entity)

    # Adding PoE status binary sensors, only for keys the switch reports
    poe_ports = getattr(gs_switch.api, "poe_ports", None) or []
    poe_data = coordinator_switch_infos.data
    for poe_port in poe_ports:
        for poe_sensor_key, poe_sensor_data in POE_STATUS_TEMPLATE.items():
            key = poe_sensor_key.format(port=poe_port)
            if poe_data is not None and key not in poe_data:
                continue
            description = NetgearBinarySensorEntityDescription(
                key=key,
                name=poe_sensor_data["name"].format(port=poe_port),
                device_class=poe_sensor_data["device_class"],
                icon=poe_sensor_data.get("icon"),
            )
            switch_entities.append(
                NetgearRouterBinarySensorEntity(
                    coordinator=coordinator_switch_infos,
                    switch=gs_switch,
                    entity_description=description,
                )
            )

    async_add_entities(switch_entities)
