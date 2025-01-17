SELECT 
    t.WeekDay,
    SUM(tf.TotalAmount) AS TotalSales,
    COUNT(tf.TransactionID) AS TotalTransactions
FROM 
    transaction_fact tf
JOIN 
    time_dim t ON tf.TimeID = t.TimeID
GROUP BY 
    t.WeekDay
ORDER BY 
    FIELD(t.WeekDay, 'Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday');