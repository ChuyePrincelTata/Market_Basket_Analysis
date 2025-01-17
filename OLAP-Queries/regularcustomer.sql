SELECT 
    c.CustomerID,
    c.CustomerName,  -- Assuming there's a CustomerName field
    COUNT(tf.TransactionID) AS TransactionCount
FROM 
    customer_dim c
JOIN 
    transaction_fact tf ON c.CustomerID = tf.CustomerID
GROUP BY 
    c.CustomerID, 
    c.CustomerName
ORDER BY 
    TransactionCount DESC
LIMIT 10;  -- Adjust the limit as needed