-- How many loyalty account holders are there in each tier? Show the tier and the count.
SELECT count(*) tier FROM loyalty_accounts;
-- Show each order's ID next to the name of the restaurant it came from.
SELECT orders.order_id,restaurants.name FROM orders,restaurants 
WHERE orders.restaurant_id=restaurants.restaurant_id;
-- Show each menu item's name next to its restaurant's name.
SELECT menu_items.name,restaurants.name FROM menu_items,restaurants
WHERE menu_items.restaurant_id=restaurants.restaurant_id;
-- Show each loyalty account's tier next to the customer's name.
SELECT customers.name,loyalty_accounts.tier FROM loyalty_accounts,customers
WHERE customers.customer_id=loyalty_accounts.customer_id;
-- List all orders from Italian restaurants, newest first.
SELECT orders.orders_id FROM orders,restaurants
WHERE orders.restaurant_id=restaurants.restaurant_id AND restaurants.cusine="Italian";
 
-- Show every reward transaction with the reward's name instead of its ID.

-- How many menu items does each restaurant offer? Show the restaurant's name.

-- How many orders has each driver delivered? Show the driver's name, busiest first.

-- Which reward has been used the most? Show its name.

-- Challenge: What is the average rating of reviews for each restaurant? Show the restaurant's name, rounded to 1 decimal place.
