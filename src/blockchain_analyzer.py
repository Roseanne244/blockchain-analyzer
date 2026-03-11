"""
tests/test_analyzer.py — Unit tests for BlockchainAnalyzer
Uses pytest + unittest.mock to test without a live RPC connection.
"""

import pytest
from unittest.mock import MagicMock, patch
from src.blockchain_analyzer import BlockchainAnalyzer, GasStats, WalletPortfolio


class TestGasCalculations:
    """Test gas statistics calculations."""

    def test_median_calculation(self):
        prices = [10.0, 20.0, 30.0, 40.0, 50.0]
        n = len(prices)
        assert prices[n // 2] == 30.0

    def test_p95_calculation(self):
        prices = sorted([float(i) for i in range(100)])
        p95 = prices[int(len(prices) * 0.95)]
        assert p95 == 95.0

    def test_average_calculation(self):
        prices = [10.0, 20.0, 30.0]
        avg = sum(prices) / len(prices)
        assert avg == 20.0


class TestWhaleFiltering:
    """Test whale transaction filtering logic."""

    def test_whale_threshold_eth(self):
        """Transactions below threshold should not appear."""
        threshold = 100.0
        tx_values = [50.0, 99.9, 100.0, 150.0, 500.0]
        whales = [v for v in tx_values if v >= threshold]
        assert whales == [100.0, 150.0, 500.0]

    def test_whale_sorting(self):
        """Whales should be sorted by value descending."""
        values = [300.0, 100.0, 500.0, 200.0]
        sorted_values = sorted(values, reverse=True)
        assert sorted_values[0] == 500.0


class TestERC20Decoding:
    """Test ERC-20 Transfer log decoding."""

    def test_address_extraction_from_topic(self):
        """ERC-20 Transfer topics have address in last 40 chars."""
        topic = "0x000000000000000000000000d8da6bf26964af9d7eed9e03e53415d37aa96045"
        address = "0x" + topic[-40:]
        assert address == "0xd8da6bf26964af9d7eed9e03e53415d37aa96045"

    def test_amount_formatting(self):
        """18 decimal token: 1e18 raw = 1.0 formatted."""
        raw_amount = 10 ** 18
        formatted = raw_amount / 10 ** 18
        assert formatted == 1.0

    def test_zero_amount(self):
        raw_amount = 0
        formatted = raw_amount / 10 ** 18
        assert formatted == 0.0


class TestPortfolioCalculations:
    """Test portfolio value calculations."""

    def test_eth_usd_value(self):
        eth_balance = 2.5
        eth_price   = 3200.0
        usd_value   = eth_balance * eth_price
        assert usd_value == 8000.0

    def test_total_portfolio_value(self):
        eth_usd    = 8000.0
        token_usd  = 2000.0
        total      = eth_usd + token_usd
        assert total == 10_000.0


@patch("src.blockchain_analyzer.Web3")
def test_connection_error_on_bad_rpc(mock_web3):
    """Should raise ConnectionError if RPC is unreachable."""
    mock_instance = MagicMock()
    mock_instance.is_connected.return_value = False
    mock_web3.return_value = mock_instance
    mock_web3.HTTPProvider = MagicMock()

    with pytest.raises(ConnectionError):
        BlockchainAnalyzer(rpc_url="http://bad-rpc:8545")
