SELECT 
    t.Year,
    SUM(tf.TotalAmount) AS TotalSales
FROM 
    transaction_fact tf
JOIN 
    time_dim t ON tf.TimeID = t.TimeID
GROUP BY 
    t.Year
ORDER BY 
    t.Year;