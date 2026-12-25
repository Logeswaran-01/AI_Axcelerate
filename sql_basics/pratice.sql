CREATE DATABASE SQLPracticeDB;
USE SQLPracticeDB;

CREATE TABLE Departments (
    DeptID INT PRIMARY KEY,
    DeptName VARCHAR(50)
);
CREATE TABLE Employees (
    EmpID INT PRIMARY KEY,
    EmpName VARCHAR(50),
    DeptID INT,
    Salary INT,
    ManagerID INT,
    FOREIGN KEY (DeptID) REFERENCES Departments(DeptID)
);
INSERT INTO Departments VALUES
(10, 'IT'), (20, 'HR'), (30, 'Sales'), (40, 'Finance');
INSERT INTO Employees VALUES
(101, 'Arun', 10, 50000, NULL),
(102, 'Priya', 10, 60000, 101),
(103, 'Kavin', 10, 50000, 101),
(104, 'Divya', 20, 40000, NULL),
(105, 'Ravi', 20, 45000, 104),
(106, 'Meena', 20, 55000, 104),
(107, 'Vijay', 30, 35000, NULL),
(108, 'Ajith', 30, 45000, 107),
(109, 'Surya', 30, 55000, 107),
(110, 'Nila', NULL, 42000, NULL);

-- Question 1
select EmpName, Salary from Employees 
order by salary desc,EmpID asc
limit 3 offset 3;

select d.EmpName,e.EmpName from Employees d
left join Employees e on e.EmpID=d.ManagerId

select EmpName, rank()over(partition by deptID order by salary desc) from Employees;
