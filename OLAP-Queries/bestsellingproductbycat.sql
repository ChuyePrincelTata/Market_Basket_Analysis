WITH RankedProducts AS (
    SELECT 
        p.Category,
        p.ProductName,
        SUM(tif.Quantity) AS TotalQuantitySold,
        SUM(tif.Amount) AS TotalSalesAmount,
        ROW_NUMBER() OVER (PARTITION BY p.Category ORDER BY SUM(tif.Quantity) DESC) AS Rank
    FROM 
        transaction_item_fact tif
    JOIN 
        product_dim p ON tif.ProductID = p.ProductID
    GROUP BY 
        p.Category, p.ProductName
)

SELECT 
    rp.Category,
    rp.ProductName,
    rp.TotalQuantitySold,
    rp.TotalSalesAmount
FROM 
    RankedProducts rp
WHERE 
    rp.Rank = 1
ORDER BY 
    rp.Category;
