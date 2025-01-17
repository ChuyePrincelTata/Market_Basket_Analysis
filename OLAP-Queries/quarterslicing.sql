SELECT 
    YEAR(td.Date) AS Year,
    QUARTER(td.Date) AS Quarter,
    SUM(tf.TotalAmount) AS TotalSales
FROM 
    transaction_fact tf
JOIN 
    time_dim td ON tf.TimeID = td.TimeID
GROUP BY 
    YEAR(td.Date),
    QUARTER(td.Date)
ORDER BY 
    TotalSales DESC;