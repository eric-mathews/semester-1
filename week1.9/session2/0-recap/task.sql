.headers on
.mode column

-- add tasks below
-- sqlite3 database_file.db to open the database
-- .read sql_file.sql to run the queries
SELECT menu_items.name,menu_items.price FROM menu_items,restaurants 
    WHERE 10<price<100 --doesnt work need to split between 10<price AND price<100
        AND restaurants.restaurant_id=1 
        AND restaurants.restaurant_id=menu_items.restaurant_id;
--SELECT * FROM restaurants WHERE hygiene_rating=5;
