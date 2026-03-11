# 🔍 Blockchain Analyzer

A Python-based **on-chain analytics engine** for Ethereum. Tracks whale wallets, scans ERC-20 transfers, analyzes gas prices, and generates portfolio snapshots all from real blockchain data.

> Built with web3.py + rich CLI output. No paid API needed.

---

## Features

| Mode | Description |
|------|-------------|
| 🐋 `whale` | Detect large ETH movements above a threshold |
| ⛽ `gas` | Statistical gas analysis (avg, median, p95) |
| 💼 `portfolio` | Full wallet snapshot with ETH balance |
| 📊 `transfers` | Scan ERC-20 Transfer events for any token |

---

## Demo Output

```
✅ Connected to Ethereum | Chain ID: 1 | Latest block: 21,847,392

🐋 Whale Tracker
Scanning blocks 21,847,382 → 21,847,392
Threshold: 100 ETH ($320,000)

┌──────────────────┬────────────┬────────────┬──────────┬─────────────┬─────────────────┐
│ TX Hash          │ From       │ To         │ ETH      │ USD         │ Type            │
├──────────────────┼────────────┼────────────┼──────────┼─────────────┼─────────────────┤
│ 0x4a8f2d...      │ 0xd8dA6B.. │ 0x3fC91A.. │ 500.00   │ $1,600,000  │ contract_call   │
│ 0x7c12ef...      │ 0xAb5801.. │ 0xBE0eB5.. │ 250.00   │ $800,000    │ transfer        │
│ 0x9e34ab...      │ 0x220866.. │ 0xDA9dfA.. │ 120.00   │ $384,000    │ contract_call   │
└──────────────────┴────────────┴────────────┴──────────┴─────────────┴─────────────────┘
Total whale txs found: 3
```

---

## Installation

```bash
git clone https://github.com/Roseanne244/blockchain-analyzer.git
cd blockchain-analyzer

python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

---

## Usage

```bash
# Track whale movements > 100 ETH in last 10 blocks
python src/blockchain_analyzer.py --mode whale --blocks 10 --threshold 100

# Analyze gas prices (last 20 blocks)
python src/blockchain_analyzer.py --mode gas --blocks 20

# Get wallet portfolio (vitalik.eth)
python src/blockchain_analyzer.py --mode portfolio \
  --address 0xd8dA6BF26964aF9D7eEd9e03E53415D37aA96045

# Scan USDC transfers (last 50 blocks)
python src/blockchain_analyzer.py --mode transfers \
  --token 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48

# Export results to JSON
python src/blockchain_analyzer.py --mode whale --blocks 20 --export whales.json

# Use custom RPC (Alchemy/Infura)
python src/blockchain_analyzer.py --mode whale \
  --rpc https://eth-mainnet.alchemyapi.io/v2/YOUR_KEY
```

---

## Environment Variables

```bash
cp .env.example .env
```

```env
ETH_RPC_URL=https://eth.llamarpc.com   # Free public RPC
ETHERSCAN_API_KEY=your_key_here        # Optional
```

---

## Run Tests

```bash
pip install pytest
pytest tests/ -v
```

```
tests/test_analyzer.py::TestGasCalculations::test_median_calculation PASSED
tests/test_analyzer.py::TestGasCalculations::test_p95_calculation    PASSED
tests/test_analyzer.py::TestWhaleFiltering::test_whale_threshold_eth PASSED
tests/test_analyzer.py::TestERC20Decoding::test_address_extraction   PASSED
tests/test_analyzer.py::TestPortfolioCalculations::test_eth_usd      PASSED

5 passed in 0.12s
```

---

## Project Structure

```
blockchain-analyzer/
├── src/
│   └── blockchain_analyzer.py  ← Main analytics engine
├── tests/
│   └── test_analyzer.py        ← Unit tests (pytest)
├── scripts/
│   └── monitor.py              ← Continuous block monitoring
├── requirements.txt
├── .env.example
└── README.md
```

---

## Tech Stack

`Python 3.11+` `web3.py` `eth-utils` `rich` `requests` `pytest`

---

## License

MIT
