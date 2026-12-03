CREATE TABLE loyalty_accounts (
customer_id INT
rewards_id INT
rewards NOT null,
tier TYPE CHECK (tier_required IN ('bronze','silver','gold')),
PRIMARY KEY (rewards_id,customer_id),
FOREIGN KEY (customer_id)
REFERENCES customer(customer_id)
);