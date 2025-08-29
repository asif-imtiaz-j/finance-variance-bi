-- Star schema sketch
CREATE TABLE DimDate (
  Date DATE PRIMARY KEY,
  Year INT,
  Month INT,
  MonthName VARCHAR(15)
);

CREATE TABLE DimDept (
  DeptKey INT PRIMARY KEY,
  DeptName VARCHAR(100)
);

CREATE TABLE FactFinancials (
  TxnDate DATE,
  DeptKey INT,
  Account INT,
  BudgetAmount NUMERIC(18,2),
  ActualAmount NUMERIC(18,2),
  CONSTRAINT fk_dept FOREIGN KEY (DeptKey) REFERENCES DimDept(DeptKey)
);
