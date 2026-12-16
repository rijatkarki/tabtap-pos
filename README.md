# TabTap | Restaurant POS

TabTap is a Python desktop demo for taking dine-in and takeout orders. Staff can add items in the terminal, check the running total and complete an order without leaving the menu. Tkinter dialogs handle order type and loyalty enrollment.

## Run it

Use Python 3.11 or newer with Tkinter on a desktop. No third-party packages are required. Open a terminal in the project folder and run:

~~~sh
python tabtap.py
~~~

On Windows you can also use `py tabtap.py`. Keep the terminal open for input.

## Try a takeout order

Choose takeout, then **Order Food**. Add one Chicken Dumplings and one Samosa. Select **Quick Pay** and skip loyalty for a guest checkout.

| Receipt | Amount |
| --- | ---: |
| Chicken Dumplings | $10.00 |
| Samosa | $5.00 |
| Tax (10%) | $1.50 |
| **Total** | **$16.50** |

The app saves an itemized receipt and exits. Run it again to start another order. Returning members can use a phone number and last name to access their rewards.

## Tests

Run `python -m unittest -v` to simulate checkout with a first-order coupon and check reward limits. The tests use fictional data and simulate the pop-up responses.

## Scope and privacy

This student project uses a fixed tax rate and does not process payments. Use fictional details only. The app stores customer records in `file1.json` and receipts in `TabTap_receipts.txt` as plain text in the working directory. Git ignores both files.

Developed by Rijat Karki.
