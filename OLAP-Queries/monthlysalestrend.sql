SELECT 
    t.Year,
    t.Month,
    SUM(tf.TotalAmount) AS TotalSales
FROM 
    transaction_fact tf
JOIN 
    time_dim t ON tf.TimeID = t.TimeID
GROUP BY 
    t.Year, t.Month
ORDER BY 
    t.Year, t.Month;