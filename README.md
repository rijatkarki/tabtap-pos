# TabTap | Restaurant POS

TabTap is a Python point-of-sale demo for restaurants. It brings order entry, checkout and customer rewards into one workflow. Each order produces an itemized receipt, and returning customers keep their rewards between visits.

## How it works

- **Order entry** uses a terminal menu and Tkinter dialogs for dine-in and takeout orders.
- **Checkout** applies eligible rewards and coupons before calculating tax.
- **Customer records** use a Python dictionary backed by a local JSON file.

## Development

I used AI to help check my code for errors and refine checkout messages. The automated tests cover a first-order coupon, saved rewards and limits on discounts.

Run from a desktop terminal with Python 3.11+ and Tkinter. No third-party packages are required.

| Task | Command |
| --- | --- |
| Start TabTap | `python tabtap.py` |
| Run tests | `python -m unittest -v` |

## Demo limits

TabTap uses a fixed 10% tax rate and does not process payments. Use fictional data only. Customer details and receipts are stored in plain text in `file1.json` and `TabTap_receipts.txt`. Git ignores both files.
