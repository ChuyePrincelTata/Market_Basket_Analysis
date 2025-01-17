SELECT 
    CASE 
        WHEN Date LIKE '%-06-%' OR Date LIKE '%-07-%' OR Date LIKE '%-08-%' THEN 'holiday' 
        ELSE 'non-holiday' 
    END AS PeriodType,
    SUM(TotalAmount) AS SalesAmount
FROM 
    transaction_fact tf
JOIN 
    time_dim td ON tf.TimeID = td.TimeID
GROUP BY 
    CASE 
        WHEN Date LIKE '%-06-%' OR Date LIKE '%-07-%' OR Date LIKE '%-08-%' THEN 'holiday' 
        ELSE 'non-holiday' 
    END;