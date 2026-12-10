--email 1
SELECT 
    m.name AS item_name,
    m.item_id,
    m.restaurant_id
FROM menu_items m
LEFT JOIN order_items oi
    ON  m.item_id=oi.item_id;