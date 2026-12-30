from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from pyloxone_api.discover import discover


@pytest.mark.parametrize("unrelated", [b"unrelated", b"\xff"])
async def test_discover_ignores_unrelated_datagrams(unrelated):
    reply = b"LoxLIVE: test 192.168.1.10:80 firmware"
    loop = MagicMock()
    loop.time.return_value = 0
    loop.sock_recv = AsyncMock(side_effect=[unrelated, reply])
    with patch("pyloxone_api.discover.asyncio.get_running_loop", return_value=loop), patch("pyloxone_api.discover.socket.socket"):
        assert await discover() == ("192.168.1.10", 80, reply.decode())
