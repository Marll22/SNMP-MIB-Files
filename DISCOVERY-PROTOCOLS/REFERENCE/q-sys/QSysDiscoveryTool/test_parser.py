"""
Tests for qsys_discovery.parser — QDP XML -> Device conversion.

Coverage targets:
1. Full parse of the canonical sample XML — every field asserted.
2. _parse_bool with all valid inputs and invalid inputs.
3. _parse_secure_comm with all SecureCommStatus values plus an unknown string.
4. Missing required field -> ParseError.
5. Non-QDP root tag -> ParseError.
6. Optional fields absent -> default to empty string.
7. Whitespace / newline-polluted XML -> same result as clean XML.
"""

from __future__ import annotations

import sys
import os
import textwrap
import pytest

# ── Path setup ────────────────────────────────────────────────────────────────
# Allow running with plain `pytest` from the project root without installing the
# package, by prepending the src directory to sys.path.
_SRC = os.path.join(os.path.dirname(__file__), "..", "src")
if _SRC not in sys.path:
    sys.path.insert(0, _SRC)

from qsys_discovery.models import ParseError, SecureCommStatus
from qsys_discovery.parser import (
    _optional_text,
    _parse_bool,
    _parse_secure_comm,
    _require_text,
    parse_qdp_response,
)
import xml.etree.ElementTree as ET

# ── Fixtures / shared data ────────────────────────────────────────────────────

SAMPLE_SOURCE_IP = "10.10.2.18"

# Canonical sample XML as provided by a real Q-Sys Core device.
SAMPLE_XML = textwrap.dedent("""\
    <QDP>
    <control>
    <role>core</role>
    <design_pretty>Test2</design_pretty>
    <design_code>rXPTQh7hGy8e</design_code>
    <primary>1</primary>
    <redundant>0</redundant>
    <device_ref>device.core.core-4d2c</device_ref>
    <ref>control.rXPTQh7hGy8e.core.primary</ref>
    </control>
    <device>
    <type>core</type>
    <name>core-4d2c</name>
    <part_number>Core 8 Flex</part_number>
    <platform>core</platform>
    <aux_a_ip></aux_a_ip>
    <aux_b_ip></aux_b_ip>
    <lan_a_ip>10.10.2.18</lan_a_ip>
    <lan_b_ip></lan_b_ip>
    <lan_a_lldp>c4:72:95:3a:46:28+</lan_a_lldp>
    <lan_b_lldp></lan_b_lldp>
    <ref>device.core.core-4d2c</ref>
    <is_virtual>false</is_virtual>
    <secure_comm>enabled</secure_comm>
    <web_cfg_url>/network-settings</web_cfg_url>
    <https_server_up>true</https_server_up>
    </device>
    </QDP>
""")

# Same XML but with literal \n characters injected inside tag text values,
# mimicking firmware that embeds newlines in the XML payload.
NEWLINE_POLLUTED_XML = textwrap.dedent("""\
    <QDP>
    <control>
    <role>core\n</role>
    <design_pretty>\nTest2\n</design_pretty>
    <design_code>rXPTQh7hGy8e</design_code>
    <primary>1</primary>
    <redundant>0</redundant>
    <device_ref>device.core.core-4d2c</device_ref>
    <ref>control.rXPTQh7hGy8e.core.primary</ref>
    </control>
    <device>
    <type>core</type>
    <name>core-4d2c\n</name>
    <part_number>Core 8 Flex</part_number>
    <platform>core</platform>
    <aux_a_ip></aux_a_ip>
    <aux_b_ip></aux_b_ip>
    <lan_a_ip>10.10.2.18</lan_a_ip>
    <lan_b_ip></lan_b_ip>
    <lan_a_lldp>c4:72:95:3a:46:28+</lan_a_lldp>
    <lan_b_lldp></lan_b_lldp>
    <ref>device.core.core-4d2c</ref>
    <is_virtual>false</is_virtual>
    <secure_comm>enabled</secure_comm>
    <web_cfg_url>/network-settings</web_cfg_url>
    <https_server_up>true</https_server_up>
    </device>
    </QDP>
""")


# ── 1. Full-parse — assert every field ───────────────────────────────────────

class TestParseQdpResponseFullSample:
    """Parse the canonical sample XML and assert every field value."""

    def setup_method(self) -> None:
        self.device = parse_qdp_response(SAMPLE_SOURCE_IP, SAMPLE_XML)

    def test_source_ip(self) -> None:
        assert self.device.source_ip == "10.10.2.18"

    # control block
    def test_control_role(self) -> None:
        assert self.device.control.role == "core"

    def test_control_design_pretty(self) -> None:
        assert self.device.control.design_pretty == "Test2"

    def test_control_design_code(self) -> None:
        assert self.device.control.design_code == "rXPTQh7hGy8e"

    def test_control_is_primary(self) -> None:
        assert self.device.control.is_primary is True

    def test_control_is_redundant(self) -> None:
        assert self.device.control.is_redundant is False

    def test_control_device_ref(self) -> None:
        assert self.device.control.device_ref == "device.core.core-4d2c"

    def test_control_ref(self) -> None:
        assert self.device.control.control_ref == "control.rXPTQh7hGy8e.core.primary"

    # device block
    def test_device_type(self) -> None:
        assert self.device.device_type == "core"

    def test_device_name(self) -> None:
        assert self.device.name == "core-4d2c"

    def test_device_part_number(self) -> None:
        assert self.device.part_number == "Core 8 Flex"

    def test_device_platform(self) -> None:
        assert self.device.platform == "core"

    def test_device_ref(self) -> None:
        assert self.device.device_ref == "device.core.core-4d2c"

    def test_device_is_virtual(self) -> None:
        assert self.device.is_virtual is False

    def test_device_secure_comm(self) -> None:
        assert self.device.secure_comm == SecureCommStatus.ENABLED

    def test_device_web_cfg_url(self) -> None:
        assert self.device.web_cfg_url == "/network-settings"

    def test_device_https_server_up(self) -> None:
        assert self.device.https_server_up is True

    # network addresses
    def test_network_lan_a_ip(self) -> None:
        assert self.device.network.lan_a_ip == "10.10.2.18"

    def test_network_lan_b_ip(self) -> None:
        assert self.device.network.lan_b_ip == ""

    def test_network_aux_a_ip(self) -> None:
        assert self.device.network.aux_a_ip == ""

    def test_network_aux_b_ip(self) -> None:
        assert self.device.network.aux_b_ip == ""

    def test_network_lan_a_lldp(self) -> None:
        assert self.device.network.lan_a_lldp == "c4:72:95:3a:46:28+"

    def test_network_lan_b_lldp(self) -> None:
        assert self.device.network.lan_b_lldp == ""

    def test_design_files_default_empty(self) -> None:
        # design_files is populated later during HTTP enrichment.
        assert self.device.design_files == ()


# ── 2. _parse_bool ────────────────────────────────────────────────────────────

class TestParseBool:
    """_parse_bool must handle every valid input and reject anything else."""

    def test_true_string(self) -> None:
        assert _parse_bool("true") is True

    def test_true_uppercase(self) -> None:
        # Case-insensitive normalisation.
        assert _parse_bool("True") is True

    def test_true_mixed_case(self) -> None:
        assert _parse_bool("TRUE") is True

    def test_one_string(self) -> None:
        assert _parse_bool("1") is True

    def test_false_string(self) -> None:
        assert _parse_bool("false") is False

    def test_false_uppercase(self) -> None:
        assert _parse_bool("FALSE") is False

    def test_zero_string(self) -> None:
        assert _parse_bool("0") is False

    def test_whitespace_trimmed_true(self) -> None:
        # Values from XML may have leading/trailing whitespace.
        assert _parse_bool("  true  ") is True

    def test_whitespace_trimmed_false(self) -> None:
        assert _parse_bool("  false  ") is False

    def test_invalid_yes_raises(self) -> None:
        with pytest.raises(ParseError):
            _parse_bool("yes")

    def test_invalid_no_raises(self) -> None:
        with pytest.raises(ParseError):
            _parse_bool("no")

    def test_invalid_empty_raises(self) -> None:
        with pytest.raises(ParseError):
            _parse_bool("")

    def test_invalid_two_raises(self) -> None:
        with pytest.raises(ParseError):
            _parse_bool("2")

    def test_invalid_none_string_raises(self) -> None:
        with pytest.raises(ParseError):
            _parse_bool("none")


# ── 3. _parse_secure_comm ─────────────────────────────────────────────────────

class TestParseSecureComm:
    """_parse_secure_comm must map all known values and default to UNKNOWN."""

    def test_enabled(self) -> None:
        assert _parse_secure_comm("enabled") == SecureCommStatus.ENABLED

    def test_enabled_uppercase(self) -> None:
        assert _parse_secure_comm("ENABLED") == SecureCommStatus.ENABLED

    def test_disabled(self) -> None:
        assert _parse_secure_comm("disabled") == SecureCommStatus.DISABLED

    def test_disabled_mixed_case(self) -> None:
        assert _parse_secure_comm("Disabled") == SecureCommStatus.DISABLED

    def test_unknown_string(self) -> None:
        assert _parse_secure_comm("partial") == SecureCommStatus.UNKNOWN

    def test_empty_string(self) -> None:
        assert _parse_secure_comm("") == SecureCommStatus.UNKNOWN

    def test_unexpected_value(self) -> None:
        assert _parse_secure_comm("negotiating") == SecureCommStatus.UNKNOWN

    def test_whitespace_trimmed(self) -> None:
        assert _parse_secure_comm("  enabled  ") == SecureCommStatus.ENABLED


# ── 4. Missing required field -> ParseError ───────────────────────────────────

class TestMissingRequiredFields:
    """Removing any required field from SAMPLE_XML must raise ParseError."""

    def _xml_without(self, tag: str) -> str:
        """Return SAMPLE_XML with the opening and closing of *tag* removed."""
        import re
        return re.sub(rf"<{tag}>[^<]*</{tag}>", "", SAMPLE_XML)

    def test_missing_role(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, self._xml_without("role"))

    def test_missing_design_pretty(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, self._xml_without("design_pretty"))

    def test_missing_design_code(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, self._xml_without("design_code"))

    def test_missing_primary(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, self._xml_without("primary"))

    def test_missing_redundant(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, self._xml_without("redundant"))

    def test_missing_device_name(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, self._xml_without("name"))

    def test_missing_device_type(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, self._xml_without("type"))

    def test_missing_is_virtual(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, self._xml_without("is_virtual"))

    def test_missing_https_server_up(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, self._xml_without("https_server_up"))


# ── 5. Non-QDP root tag -> ParseError ────────────────────────────────────────

class TestNonQdpRootTag:
    """Any XML whose root is not <QDP> must raise ParseError."""

    def test_wrong_root_tag(self) -> None:
        xml = SAMPLE_XML.replace("<QDP>", "<DISCOVERY>").replace("</QDP>", "</DISCOVERY>")
        with pytest.raises(ParseError, match="QDP"):
            parse_qdp_response(SAMPLE_SOURCE_IP, xml)

    def test_html_root(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, "<html><body>hello</body></html>")

    def test_totally_invalid_xml(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, "not xml at all")

    def test_empty_string(self) -> None:
        with pytest.raises(ParseError):
            parse_qdp_response(SAMPLE_SOURCE_IP, "")


# ── 6. Optional fields absent -> default to empty string ─────────────────────

class TestOptionalFieldsAbsent:
    """When optional IP/LLDP elements are absent the Device should not crash."""

    MINIMAL_XML = textwrap.dedent("""\
        <QDP>
        <control>
        <role>core</role>
        <design_pretty>MinimalDesign</design_pretty>
        <design_code>ABCDEF123456</design_code>
        <primary>1</primary>
        <redundant>0</redundant>
        <device_ref>device.core.core-0000</device_ref>
        <ref>control.ABCDEF123456.core.primary</ref>
        </control>
        <device>
        <type>core</type>
        <name>core-0000</name>
        <part_number>Core 110f</part_number>
        <platform>core</platform>
        <lan_a_ip>192.168.1.1</lan_a_ip>
        <ref>device.core.core-0000</ref>
        <is_virtual>false</is_virtual>
        <secure_comm>disabled</secure_comm>
        <web_cfg_url>/network-settings</web_cfg_url>
        <https_server_up>false</https_server_up>
        </device>
        </QDP>
    """)

    def setup_method(self) -> None:
        self.device = parse_qdp_response("192.168.1.1", self.MINIMAL_XML)

    def test_lan_b_ip_defaults_empty(self) -> None:
        assert self.device.network.lan_b_ip == ""

    def test_aux_a_ip_defaults_empty(self) -> None:
        assert self.device.network.aux_a_ip == ""

    def test_aux_b_ip_defaults_empty(self) -> None:
        assert self.device.network.aux_b_ip == ""

    def test_lan_a_lldp_defaults_empty(self) -> None:
        assert self.device.network.lan_a_lldp == ""

    def test_lan_b_lldp_defaults_empty(self) -> None:
        assert self.device.network.lan_b_lldp == ""

    def test_secure_comm_disabled(self) -> None:
        assert self.device.secure_comm == SecureCommStatus.DISABLED

    def test_https_server_up_false(self) -> None:
        assert self.device.https_server_up is False


# ── 7. Whitespace / newline-polluted XML -> same result as clean XML ──────────

class TestNewlinePollutedXml:
    """Firmware that embeds \\n in text nodes must still parse correctly."""

    def setup_method(self) -> None:
        self.clean = parse_qdp_response(SAMPLE_SOURCE_IP, SAMPLE_XML)
        self.polluted = parse_qdp_response(SAMPLE_SOURCE_IP, NEWLINE_POLLUTED_XML)

    def test_role_matches(self) -> None:
        assert self.polluted.control.role == self.clean.control.role

    def test_design_pretty_matches(self) -> None:
        assert self.polluted.control.design_pretty == self.clean.control.design_pretty

    def test_name_matches(self) -> None:
        assert self.polluted.name == self.clean.name

    def test_lan_a_ip_matches(self) -> None:
        assert self.polluted.network.lan_a_ip == self.clean.network.lan_a_ip

    def test_is_primary_matches(self) -> None:
        assert self.polluted.control.is_primary == self.clean.control.is_primary

    def test_secure_comm_matches(self) -> None:
        assert self.polluted.secure_comm == self.clean.secure_comm

    def test_leading_trailing_whitespace_ignored(self) -> None:
        # Packet may have leading/trailing whitespace around the XML payload.
        padded = f"\n\n  {SAMPLE_XML}  \n\n"
        device = parse_qdp_response(SAMPLE_SOURCE_IP, padded)
        assert device.name == "core-4d2c"


# ── Helpers: _require_text and _optional_text unit tests ─────────────────────

class TestRequireText:
    """Low-level XML extraction helpers."""

    def _root(self, xml: str) -> ET.Element:
        return ET.fromstring(xml)

    def test_present_and_non_empty(self) -> None:
        root = self._root("<root><child>hello</child></root>")
        assert _require_text(root, "child", "1.2.3.4") == "hello"

    def test_strips_whitespace(self) -> None:
        root = self._root("<root><child>  hello  </child></root>")
        assert _require_text(root, "child", "1.2.3.4") == "hello"

    def test_missing_element_raises(self) -> None:
        root = self._root("<root></root>")
        with pytest.raises(ParseError):
            _require_text(root, "child", "1.2.3.4")

    def test_empty_text_raises(self) -> None:
        root = self._root("<root><child></child></root>")
        with pytest.raises(ParseError):
            _require_text(root, "child", "1.2.3.4")

    def test_whitespace_only_raises(self) -> None:
        root = self._root("<root><child>   </child></root>")
        with pytest.raises(ParseError):
            _require_text(root, "child", "1.2.3.4")


class TestOptionalText:
    """_optional_text must return default instead of raising."""

    def _root(self, xml: str) -> ET.Element:
        return ET.fromstring(xml)

    def test_present_returns_text(self) -> None:
        root = self._root("<root><child>value</child></root>")
        assert _optional_text(root, "child") == "value"

    def test_absent_returns_default(self) -> None:
        root = self._root("<root></root>")
        assert _optional_text(root, "child") == ""

    def test_absent_custom_default(self) -> None:
        root = self._root("<root></root>")
        assert _optional_text(root, "child", "N/A") == "N/A"

    def test_empty_element_returns_default(self) -> None:
        root = self._root("<root><child></child></root>")
        assert _optional_text(root, "child") == ""

    def test_whitespace_only_returns_default(self) -> None:
        root = self._root("<root><child>   </child></root>")
        assert _optional_text(root, "child") == ""

    def test_strips_whitespace(self) -> None:
        root = self._root("<root><child>  val  </child></root>")
        assert _optional_text(root, "child") == "val"
