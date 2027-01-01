"""
UDP multicast discovery engine.

Responsibilities:
- Create and configure a UDP socket per port.
- Send DISCOVERY_MESSAGE to the multicast group.
- Collect raw XML response strings within the timeout window.
- Post LogEvent / ProgressEvent items to the shared ScanQueue.
- De-duplicate responses by source IP so the caller never sees the same
  device twice (a device may respond on multiple ports).

This module is side-effect-free with respect to the UI; all communication
back to the main thread goes through the queue.
"""

from __future__ import annotations

import select
import socket
import struct
import time
from collections.abc import Iterator

from qsys_discovery.models import (
    DEFAULT_BUFFER_SIZE,
    DEFAULT_PORTS,
    DEFAULT_TIMEOUT_SECONDS,
    DISCOVERY_MESSAGE,
    MULTICAST_GROUP,
    LogEvent,
    NetworkError,
    ProgressEvent,
    ScanConfig,
    ScanPhase,
    ScanQueue,
)


# ── Internal helpers ──────────────────────────────────────────────────────────


def _create_socket(port: int) -> socket.socket:
    """
    Create a UDP socket bound to *port* and joined to the Q-Sys multicast group.

    Raises NetworkError on any socket-level failure.
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)

        # Allow multiple processes/sockets to bind the same port simultaneously.
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

        # Bind to all interfaces on the given port so multicast packets arrive.
        sock.bind(("", port))

        # TTL=1 keeps probes on the local network segment only.
        ttl = struct.pack("b", 1)
        sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, ttl)

        # Join the Q-Sys multicast group on the default interface.
        mreq = struct.pack("4sL", socket.inet_aton(MULTICAST_GROUP), socket.INADDR_ANY)
        sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)

        return sock
    except OSError as exc:
        raise NetworkError(f"Failed to create socket on port {port}: {exc}") from exc


def _send_probe(sock: socket.socket, port: int) -> None:
    """Send the DISCOVERY_MESSAGE datagram to MULTICAST_GROUP:port."""
    sock.sendto(DISCOVERY_MESSAGE, (MULTICAST_GROUP, port))


def _collect_from_sockets(
    sockets: list[socket.socket],
    deadline: float,
    buffer_size: int,
) -> Iterator[tuple[str, str]]:
    """
    Yield (source_ip, raw_xml) pairs from *all* open sockets until *deadline*.

    Uses select() to poll all sockets in parallel so every socket receives
    the full timeout window rather than consuming the budget serially.
    Filters out echo responses that start with "Discovery:".
    """
    while True:
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            break

        try:
            readable, _, _ = select.select(sockets, [], [], min(remaining, 0.5))
        except (OSError, ValueError):
            sockets = [s for s in sockets if s.fileno() != -1]
            if not sockets:
                break
            continue

        for sock in readable:
            try:
                data, addr = sock.recvfrom(buffer_size)
            except OSError:
                continue
            source_ip: str = addr[0]
            raw_text = data.decode("utf-8", errors="replace").strip()
            if raw_text.startswith("Discovery:"):
                continue
            yield source_ip, raw_text


# ── Public API ────────────────────────────────────────────────────────────────


def run_discovery(config: ScanConfig, event_queue: ScanQueue) -> list[tuple[str, str]]:
    """
    Execute the full multicast discovery sweep across all configured ports.

    Posts ProgressEvent and LogEvent messages to *event_queue* throughout.
    Returns a list of (source_ip, raw_xml) pairs with duplicates removed
    (keyed on source_ip).

    Raises NetworkError if no socket can be created on any configured port.
    """
    event_queue.put(
        ProgressEvent(
            phase=ScanPhase.DISCOVERING,
            message="Starting multicast discovery…",
            fraction=0.0,
        )
    )

    ports: tuple[int, ...] = config.ports if config.ports else DEFAULT_PORTS
    timeout: float = config.timeout_seconds if config.timeout_seconds else DEFAULT_TIMEOUT_SECONDS
    buffer_size: int = config.buffer_size if config.buffer_size else DEFAULT_BUFFER_SIZE

    # deadline is anchored to monotonic time so wall-clock adjustments don't interfere.
    deadline = time.monotonic() + timeout

    # Track sockets that opened successfully so we can close them on exit.
    active_sockets: list[tuple[int, socket.socket]] = []
    failed_ports: list[int] = []

    # ── Open sockets and send probes ──────────────────────────────────────────
    for port in ports:
        try:
            sock = _create_socket(port)
        except NetworkError as exc:
            event_queue.put(LogEvent(level="WARNING", message=str(exc)))
            failed_ports.append(port)
            continue

        active_sockets.append((port, sock))

        try:
            _send_probe(sock, port)
            event_queue.put(
                LogEvent(level="INFO", message=f"Probe sent on port {port}")
            )
        except OSError as exc:
            event_queue.put(
                LogEvent(level="WARNING", message=f"Failed to send probe on port {port}: {exc}")
            )

    if not active_sockets:
        raise NetworkError(
            f"Could not open any socket on ports {list(ports)}. "
            "Check firewall settings and network interface availability."
        )

    if failed_ports:
        event_queue.put(
            LogEvent(
                level="WARNING",
                message=f"Skipped ports {failed_ports}; continuing with {[p for p, _ in active_sockets]}",
            )
        )

    # -- Collect responses from all open sockets concurrently ------------------
    # _collect_from_sockets uses select() so all ports share the full timeout.
    seen: dict[str, str] = {}
    open_sockets = [sock for _port, sock in active_sockets]

    event_queue.put(
        ProgressEvent(
            phase=ScanPhase.DISCOVERING,
            message=f"Listening on {len(active_sockets)} port(s)...",
            fraction=0.1,
        )
    )

    try:
        for source_ip, raw_xml in _collect_from_sockets(open_sockets, deadline, buffer_size):
            if source_ip not in seen:
                seen[source_ip] = raw_xml
                event_queue.put(
                    LogEvent(level="INFO", message=f"Response received from {source_ip}")
                )
            else:
                event_queue.put(
                    LogEvent(level="INFO", message=f"Duplicate response from {source_ip} (ignored)")
                )
    finally:
        for sock in open_sockets:
            sock.close()
    event_queue.put(
        ProgressEvent(
            phase=ScanPhase.DISCOVERING,
            message=f"Discovery complete — {len(seen)} device(s) found.",
            fraction=1.0,
        )
    )
    event_queue.put(
        LogEvent(level="INFO", message=f"Discovery sweep finished. {len(seen)} unique IP(s) found.")
    )

    return list(seen.items())
