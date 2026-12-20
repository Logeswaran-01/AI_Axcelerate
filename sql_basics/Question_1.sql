CREATE DATABASE ECOMMERCE;
USE ECOMMERCE;
CREATE TABLE Products (
    ProductID INT PRIMARY KEY,
    ProductName VARCHAR(50),
    Category VARCHAR(30),
    Price DECIMAL(10,2),
    Stock INT,
    Rating DECIMAL(2,1),
    Discount DECIMAL(5,2)
);
INSERT INTO Products(ProductID, ProductName, Category, Price, Stock, Rating, Discount)
VALUES(101, 'Samsung Phone', 'Electronics', 25000, 15, 4.5, 10),
(102, 'Nike Shoes', 'Fashion', 3500, 25, 4.2, 15),
(103, 'Apple iPhone', 'Electronics', 75000, 8, 4.8, NULL),
(104, 'Puma T-Shirt', 'Fashion', 1200, 40, 3.9, 20),
(105, 'Dell Laptop', 'Electronics', 55000, 5, 4.6, 5),
(106, 'Wooden Chair', 'Furniture', 4500, 12, 4.1, NULL),
(107, 'Samsung TV', 'Electronics', 42000, 0, 4.3, 12),
(108, 'Office Table', 'Furniture', 8500, 10, 4.0, 8),
(109, 'Adidas Shoes', 'Fashion', 5000, 18, 4.7, 10),
(110, 'HP Laptop', 'Electronics', 48000, 7, 4.4, NULL);
SELECT * FROM Products ;
-- Question 1
SELECT ProductName, Price, Rating
FROM Products
WHERE Category IN ('Electronics', 'Fashion') AND Price BETWEEN 3000 AND 60000 AND Rating > 4.2 AND Stock > 0
ORDER BY Rating DESC;
-- question 2
SELECT * FROM Products
WHERE Stock > 0 AND Category <> 'Furniture'
ORDER BY Price DESC
LIMIT 3;
--question 3
SELECT
MIN(Price) AS Minimum_Price,
MAX(Price) AS Maximum_Price,
AVG(Price) AS Average_Price,
SUM(Stock) AS Total_Stock
FROM Products
WHERE Category = 'Electronics'
AND Discount IS NOT NULL ;
--question 4
SELECT *
FROM Products
WHERE ( ProductName LIKE 'S%' OR ProductName LIKE '%Laptop' ) AND Stock <> 0;
--question 5
UPDATE Products
SET Price = Price * 1.10
WHERE Category = 'Electronics' AND Rating > 4.4 AND (Discount IS NULL OR Discount < 10) ;
-- question 6
DELETE FROM Products
WHERE Stock = 0 OR (Rating < 4.0 AND Price < 1500) ;