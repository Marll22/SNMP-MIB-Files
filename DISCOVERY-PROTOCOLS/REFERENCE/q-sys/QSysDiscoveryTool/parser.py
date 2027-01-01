"""
QDP XML -> Device parser.

Converts a raw XML string received from a multicast UDP response into a
fully typed Device dataclass.  All field coercions (bool, IP, enum) happen
here; callers receive a clean object or a ParseError.

Design notes:
- Missing optional fields (lan_b_ip, aux_a_ip, etc.) are normalised to
  empty string rather than None to keep Device fields consistently typed.
- Boolean XML text values ("true"/"false", "1"/"0") are normalised via
  _parse_bool().
- The <secure_comm> text value is mapped to SecureCommStatus; unknown
  values map to SecureCommStatus.UNKNOWN rather than raising.
"""

from __future__ import annotations

import xml.etree.ElementTree as ET

from qsys_discovery.models import (
    ControlInfo,
    Device,
    NetworkAddresses,
    ParseError,
    SecureCommStatus,
)


# ── Internal helpers ──────────────────────────────────────────────────────────


def _require_text(root: ET.Element, xpath: str, source_ip: str) -> str:
    """
    Return the text content of the element at *xpath*.

    Raises ParseError if the element is absent or has no text content.
    """
    element = root.find(xpath)
    if element is None:
        raise ParseError(
            f"Required XML element <{xpath}> not found in response from {source_ip}"
        )
    text = (element.text or "").strip()
    if not text:
        raise ParseError(
            f"Required XML element <{xpath}> is empty in response from {source_ip}"
        )
    return text


def _optional_text(root: ET.Element, xpath: str, default: str = "") -> str:
    """Return element text or *default* if the element is absent or empty."""
    element = root.find(xpath)
    if element is None:
        return default
    # Strip whitespace and embedded newlines from the firmware payload.
    return (element.text or "").strip() or default


def _parse_bool(value: str) -> bool:
    """
    Coerce "true"/"1" -> True, "false"/"0" -> False.

    Raises ParseError for unrecognised values.
    """
    normalised = value.strip().lower()
    match normalised:
        case "true" | "1":
            return True
        case "false" | "0":
            return False
        case _:
            raise ParseError(
                f"Cannot parse boolean value: {value!r}. Expected 'true', 'false', '1', or '0'."
            )


def _parse_secure_comm(value: str) -> SecureCommStatus:
    """Map raw XML text to SecureCommStatus; unknown values -> UNKNOWN."""
    normalised = value.strip().lower()
    match normalised:
        case "enabled":
            return SecureCommStatus.ENABLED
        case "disabled":
            return SecureCommStatus.DISABLED
        case _:
            # Gracefully degrade so new firmware values don't break discovery.
            return SecureCommStatus.UNKNOWN


def _parse_control(root: ET.Element, source_ip: str) -> ControlInfo:
    """Extract and validate all fields from the <control> subtree."""
    role = _require_text(root, "control/role", source_ip)
    design_pretty = _require_text(root, "control/design_pretty", source_ip)
    design_code = _require_text(root, "control/design_code", source_ip)

    # "primary" and "redundant" are boolean integers ("1"/"0") in the QDP spec.
    primary_raw = _require_text(root, "control/primary", source_ip)
    redundant_raw = _require_text(root, "control/redundant", source_ip)
    is_primary = _parse_bool(primary_raw)
    is_redundant = _parse_bool(redundant_raw)

    device_ref = _require_text(root, "control/device_ref", source_ip)
    control_ref = _require_text(root, "control/ref", source_ip)

    return ControlInfo(
        role=role,
        design_pretty=design_pretty,
        design_code=design_code,
        is_primary=is_primary,
        is_redundant=is_redundant,
        device_ref=device_ref,
        control_ref=control_ref,
    )


def _parse_network(root: ET.Element) -> NetworkAddresses:
    """Extract all IP and LLDP fields from the <device> subtree."""
    # All network address fields are optional — devices may have fewer NICs.
    return NetworkAddresses(
        lan_a_ip=_optional_text(root, "device/lan_a_ip"),
        lan_b_ip=_optional_text(root, "device/lan_b_ip"),
        aux_a_ip=_optional_text(root, "device/aux_a_ip"),
        aux_b_ip=_optional_text(root, "device/aux_b_ip"),
        lan_a_lldp=_optional_text(root, "device/lan_a_lldp"),
        lan_b_lldp=_optional_text(root, "device/lan_b_lldp"),
    )


# ── Public API ────────────────────────────────────────────────────────────────


def parse_qdp_response(source_ip: str, raw_xml: str) -> Device:
    """
    Parse a raw QDP XML string into a Device.

    Parameters
    ----------
    source_ip:
        The IP address from which the UDP datagram was received.
    raw_xml:
        The UTF-8 decoded body of the datagram.

    Returns
    -------
    Device
        A fully populated, frozen Device dataclass.

    Raises
    ------
    ParseError
        If *raw_xml* is not valid XML, the root tag is not <QDP>, or any
        required field is absent.
    """
    # Strip leading/trailing whitespace and embedded newlines that some
    # firmware versions inject around the XML declaration.
    cleaned = raw_xml.strip()

    try:
        root = ET.fromstring(cleaned)
    except ET.ParseError as exc:
        raise ParseError(
            f"Invalid XML in response from {source_ip}: {exc}"
        ) from exc

    # Enforce the QDP root tag so stray UDP packets are rejected cleanly.
    if root.tag != "QDP":
        raise ParseError(
            f"Unexpected root tag <{root.tag}> in response from {source_ip}; expected <QDP>"
        )

    control = _parse_control(root, source_ip)
    network = _parse_network(root)

    device_type = _require_text(root, "device/type", source_ip)
    name = _require_text(root, "device/name", source_ip)
    part_number = _require_text(root, "device/part_number", source_ip)
    platform = _require_text(root, "device/platform", source_ip)
    device_ref = _require_text(root, "device/ref", source_ip)

    is_virtual_raw = _require_text(root, "device/is_virtual", source_ip)
    is_virtual = _parse_bool(is_virtual_raw)

    secure_comm_raw = _require_text(root, "device/secure_comm", source_ip)
    secure_comm = _parse_secure_comm(secure_comm_raw)

    web_cfg_url = _optional_text(root, "device/web_cfg_url")

    https_server_up_raw = _require_text(root, "device/https_server_up", source_ip)
    https_server_up = _parse_bool(https_server_up_raw)

    return Device(
        source_ip=source_ip,
        control=control,
        device_type=device_type,
        name=name,
        part_number=part_number,
        platform=platform,
        network=network,
        device_ref=device_ref,
        is_virtual=is_virtual,
        secure_comm=secure_comm,
        web_cfg_url=web_cfg_url,
        https_server_up=https_server_up,
    )
