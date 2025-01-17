SELECT 
    p.Category,
    SUM(tif.Amount) AS TotalSales
FROM 
    transaction_item_fact tif
JOIN 
    product_dim p ON tif.ProductID = p.ProductID
GROUP BY 
    p.Category
ORDER BY 
    TotalSales DESC;