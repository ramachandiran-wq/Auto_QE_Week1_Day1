# Sample Business Flow

A dependency-free Python example of a simple order-to-fulfilment process.

## Business flow

1. Customer submits an order.
2. The order is validated.
3. Inventory is checked and reserved.
4. The order is confirmed and its total is calculated.
5. A shipment is prepared.

This is an in-memory learning sample, not a production order-management system.

## Requirements

- Python 3.10+
- Git

No third-party packages are needed.

## Setup

```bash
git clone https://github.com/ramachandiran-wq/Auto_QE_Week1_Day1.git
cd Auto_QE_Week1_Day1
python -m venv .venv
```

Activate the virtual environment if desired:

```bash
# macOS/Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```

## Repeatable commands

Run the sample:

```bash
python -m sample_business_flow
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

## Repository layout

```text
.
├── README.md
├── sample_business_flow.py
└── tests/
    └── test_business_flow.py
```

## What to inspect

Start with `process_order` in `sample_business_flow.py`. Follow the validation, inventory reservation, total calculation, confirmation, and shipment creation. Tests demonstrate a successful order, invalid quantity, and insufficient inventory. Inventory resets every time the program runs.
