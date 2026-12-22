"""Stress test: bot restart cycles must not accumulate threads, clients or UDP sockets.

Drives the real BotManager, XmppAdapter, xmpp-bot and slixmpp stack the way the
scheduler's main loop does, against ``localhost`` where no XMPP server listens, so
every start fails and the health monitor keeps restarting the bot. A scheduler
process once collected 15,000 UDP endpoints this way and broke DNS machine-wide.

Runs only with TASK_SCHEDULER_INTEGRATION=1 (tools/run_integration_tests.bat) and
needs the ``xmpp`` extra; it takes about two minutes.
"""

import functools
import gc
import os
import subprocess
import sys
import threading
import time
from dataclasses import dataclass
from unittest.mock import MagicMock

import pytest

from src.constants import Bot
from src.logger import Logger

pytestmark = pytest.mark.skipif(
    os.environ.get("TASK_SCHEDULER_INTEGRATION") != "1",
    reason="set TASK_SCHEDULER_INTEGRATION=1 to run the bot reconnect stress test",
)

slixmpp = pytest.importorskip("slixmpp")
xmpp_bot = pytest.importorskip("xmpp_bot")

CHECK_SECONDS = 2.0
SAMPLE_EVERY_CHECKS = 5
SAMPLES = 10
WARMUP_SAMPLES = 2
THREAD_SLACK = 2
CLIENT_LIMIT = 2
UDP_SLACK = 5

BOT_SETTINGS = {
    "jid": "stress@localhost",
    "password": "unused",
    "default_receiver": "nobody@localhost",
    "allowed_jids": "",
}


class _ConfigProvider:
    def get_bot_setting(self, key: str, fallback: str = "") -> str:
        return BOT_SETTINGS.get(key, fallback)


@dataclass(frozen=True)
class Snapshot:
    threads: int
    clients: int
    udp: int | None


def _udp_endpoints() -> int | None:
    """UDP endpoints owned by this process; None where the OS cannot report them."""
    if sys.platform != "win32":
        return None
    # Filtered here because -OwningProcess reports "no endpoints" as an error, like a failed query.
    command = (
        "$ErrorActionPreference = 'Stop'; "
        f"@(Get-NetUDPEndpoint | Where-Object OwningProcess -eq {os.getpid()}).Count"
    )
    result = subprocess.run(
        ["powershell", "-NoProfile", "-Command", command],
        capture_output=True,
        text=True,
        check=False,
    )
    count = result.stdout.strip()
    assert result.returncode == 0 and count.isdigit(), (
        f"UDP endpoint query failed (exit {result.returncode}): {result.stderr.strip() or count!r}"
    )
    return int(count)


def _snapshot() -> Snapshot:
    gc.collect()
    clients = sum(1 for obj in gc.get_objects() if isinstance(obj, slixmpp.ClientXMPP))
    return Snapshot(threading.active_count(), clients, _udp_endpoints())


@pytest.mark.timeout(900)
def test_bot_restart_cycles_keep_resources_bounded(monkeypatch: pytest.MonkeyPatch) -> None:
    # Imported here: both need the bot extra, which the importorskip calls above guard.
    from bot_commander import BotManager

    from src.bot_health import BotHealthMonitor

    fast_settings = functools.partial(xmpp_bot.Settings, connect_timeout=1, retry_delay=0.2)
    monkeypatch.setattr("bot_commander.adapters.xmpp.XmppSettings", fast_settings)
    monkeypatch.setattr("xmpp_bot.bot.MAX_RECONNECT_DELAY", 0.5)
    monkeypatch.setattr(Bot, "EXHAUSTED_RETRY_INTERVAL_SECONDS", 1)

    manager = BotManager(
        message_handler=MagicMock(), config_provider=_ConfigProvider(), bot_type="xmpp"
    )
    monitor = BotHealthMonitor(manager, MagicMock(spec=Logger))
    with pytest.raises(Exception):  # noqa: B017 - any start failure is expected here
        manager.start()

    samples: list[Snapshot] = []
    for check in range(1, SAMPLES * SAMPLE_EVERY_CHECKS + 1):
        time.sleep(CHECK_SECONDS)
        monitor.check_health()
        if check % SAMPLE_EVERY_CHECKS == 0:
            samples.append(_snapshot())
            print(
                f"Integration progress: completed {check}/{SAMPLES * SAMPLE_EVERY_CHECKS} checks "
                f"({len(samples)}/{SAMPLES} resource samples)",
                flush=True,
            )

    manager.shutdown()
    time.sleep(3)
    after = _snapshot()

    report = "\n".join(str(sample) for sample in samples) + f"\nafter shutdown: {after}"
    baseline = samples[WARMUP_SAMPLES - 1]
    steady = samples[WARMUP_SAMPLES:]
    assert max(s.threads for s in steady) <= baseline.threads + THREAD_SLACK, report
    assert max(s.clients for s in steady) <= CLIENT_LIMIT, report
    if baseline.udp is not None:
        assert max(s.udp or 0 for s in steady) <= baseline.udp + UDP_SLACK, report
    assert after.clients == 0, report
