SELECT 
    CASE 
        WHEN WeekDay IN ('Saturday', 'Sunday') THEN 'weekend' 
        ELSE 'workingday' 
    END AS DayType,
    SUM(TotalAmount) AS SalesAmount
FROM 
    transaction_fact tf
JOIN 
    time_dim td ON tf.TimeID = td.TimeID
GROUP BY 
    CASE 
        WHEN WeekDay IN ('Saturday', 'Sunday') THEN 'weekend' 
        ELSE 'workingday' 
    END;