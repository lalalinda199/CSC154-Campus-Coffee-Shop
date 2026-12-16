## Campus Coffee Shop Ordering System

A console-based ordering prototype for a campus coffee shop built for CSC-154. It supports three roles:
**Customer**, **Barista**, and **Manager**
to handle drink selection, order queuing, ingredient visibility, and basic menu/availability management.

## Features
- **Customer Mode:** Browse available drinks (Caramel Frappuccino, Vanilla Cold Foam Matcha, Chai Latte with an optional Dirty Chai extra espresso shot, Lavender Cold Brew, and Regular Latte), view order totals and in-person payment details, enter a pickup name, and submit orders to the queue.
- **Barista Mode:** View the active order, see remaining orders in the queue, check required ingredients, and mark orders as "Done."
- **Manager Mode:** View active and completed order counts, toggle menu item availability, and add seasonal drinks.

## Out of Scope
- User profiles and rewards programs
- Online payment processing
- Order cancellations

## How to Run
1. Install **Python 3**.
2. Open a terminal in the project folder.
3. Run:
   ```bash
   python coffee_shop.py
