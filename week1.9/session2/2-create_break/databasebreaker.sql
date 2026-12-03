--- Duplicate primarykey
INSERT INTO drivers(driver_id,name,vehicle,phone)
VALUES(1,"King Roshan","dinger","ipod touch");
INSERT INTO drivers(driver_id,name,vehicle,phone)
VALUES(1,"Queen Roshanina","buggati","samsung galaxy j5");
--- NULL email
INSERT INTO customers(customer_id,name,email,postcode,phone,joined_date,referred_by)
VALUES(2,"Jin(industrial)Fan",NULL,"SM19 9OG",797637463,"Yesterday",1);
--order for a driver who doesnts exist
INSERT INTO orders(order_id,customer_id,restaurant_id,driver_id,order_time,status,delivery_fee)
VALUES(1,2,2,-1,"5 mins","Your food's cold",300);
---review with a rating of 7
INSERT INTO reviews(review_id,order_id,rating,comment)
VALUES(1,1,7,"Best ive ever had");
--two customers 1 email
INSERT INTO customers(customer_id,name,email,postcode,phone,joined_date,referred_by)
VALUES(3,"Jin(industrial costco)Fan","iloveroshan554@gmail.com","SM19 9OG",7976312463,"Yesterday",1);
INSERT INTO customers(customer_id,name,email,postcode,phone,joined_date,referred_by)
VALUES(4,"Jin(industrial dyson bladeless)Fan","iloveroshan554@gmail.com","SM19 9OG",7876312463,"Yesterday",1);
