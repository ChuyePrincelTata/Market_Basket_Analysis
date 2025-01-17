SELECT c.Gender, SUM(f.TotalAmount) AS TotalRevenue
FROM customer_dim c
JOIN Transaction_Fact f ON c.customerID = f.customerID
GROUP BY c.Gender
ORDER BY TotalRevenue DESC;