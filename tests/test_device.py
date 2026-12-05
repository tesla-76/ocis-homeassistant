"""Device registry expectations for the OCIS server device."""

from __future__ import annotations

from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.ocis.const import DOMAIN

from .conftest import MOCK_CONFIG, MOCK_STATUS


async def test_server_device_is_a_service_device(hass: HomeAssistant, mock_api) -> None:
    """The server device is a service device, so HA labels its version "Version".

    The frontend prints ``Firmware: {version}`` for every device except those
    with ``entry_type == "service"`` and no ``hw_version``; see
    ``ha-device-info-card.ts``.
    """
    entry = MockConfigEntry(
        domain=DOMAIN,
        data=MOCK_CONFIG,
        options={"scan_interval": 15},
        unique_id="ocis_ocis.example.com",
    )
    entry.add_to_hass(hass)

    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    registry = dr.async_get(hass)
    device = registry.async_get_device(identifiers={(DOMAIN, "ocis_ocis.example.com")})

    assert device is not None
    assert device.entry_type == "service"
    assert device.hw_version is None
    assert device.sw_version == MOCK_STATUS["productversion"]
