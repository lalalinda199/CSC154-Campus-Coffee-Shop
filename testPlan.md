Test Plan: Campus Coffee Shop Ordering System File Tested: coffee_shop.py

•	Test 1
o	Description: Make sure a customer can place a normal order with a Dirty Chai and enter their name.
o	Action: Run the program, select 1 for Customer, pick 3 for Chai Latte, type y to add an extra shot of espresso, type 0 to complete the order, and enter Luana for the pickup name.
o	Expected Result: The system adds the Dirty Chai Latte at $5.25, shows the order total and in-person payment message, saves the name Luana, and sends the order to the shop queue.

•	Test 2
o	Description: Make sure the system stops a customer from submitting an order without a name.
o	Action: After picking a drink and selecting 0 to complete the order, press Enter (or only type spaces) when asked for a name, then type Lara on the next try.
o	Expected Result: The system refuses to send the order without a name, prints an error message saying the name cannot be blank, and only submits the order after Lara is entered.

•	Test 3
o	Description: Make sure typing letters instead of a number does not crash the program.
o	Action: Run the program and type abc on the main menu (Select your role:), then type 0 on the next prompt.
o	Expected Result: The program does not crash; it tells the user to enter a valid number and shows the menu again.

•	Test 4
o	Description: Make sure picking a drink number that is not on the menu or finishing an empty order is handled properly.
o	Action: In Customer mode, type 99 when picking a drink from the 5-item menu, and then try typing 0 before selecting any drinks.
o	Expected Result: The system prints "Invalid selection, please try again." for 99 and tells the customer to pick at least one drink before completing the order.

•	Test 5
o	Description: Make sure the barista can mark an order as "Done" and see when the queue is empty.
o	Action: With one order (Luana) in the queue, select 2 for Barista, check the order and ingredients, type done, and then open Barista mode one more time.
o	Expected Result: The system marks Luana's order as completed, prints a pickup notification, removes it from the queue, and says "No pending orders in the queue." when checked again.
