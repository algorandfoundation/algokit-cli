import socket
from unittest.mock import MagicMock, patch

from algokit.core.utils import is_network_available


def test_is_network_available_does_not_mutate_global_socket_timeout() -> None:
    previous_timeout = socket.getdefaulttimeout()
    try:
        socket.setdefaulttimeout(12.5)
        with patch("algokit.core.utils.socket.create_connection", return_value=MagicMock()) as mock_conn:
            assert is_network_available(host="127.0.0.1", port=53, timeout=0.25) is True
            mock_conn.assert_called_once_with(("127.0.0.1", 53), timeout=0.25)
        assert socket.getdefaulttimeout() == 12.5
    finally:
        socket.setdefaulttimeout(previous_timeout)
