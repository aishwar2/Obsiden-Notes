### ACID Transactions
ACID stands for:
- **Atomicity**: Ensures that all operations within a transaction are completed; if not, the transaction is aborted.
- **Consistency**: Ensures that a transaction brings the database from one valid state to another.
- **Isolation**: Ensures that concurrent transactions do not affect each other.
### Keys in Databases
- **Primary Key**: Uniquely identifies each record in a table.
- **Unique Key**: Ensures all values in a column are unique.
- **Foreign Key**: A field in one table that uniquely identifies a row of another table.
- **Composite Key**: A primary key composed of multiple columns.
### Data Types
- **CHAR**: Fixed-length character data.
- **VARCHAR**: Variable-length character data.
### Date Functions
- **strftime(‘%Y-%m-%d’, column)**: Formats the date in ‘YYYY-MM-DD’ format.
- **Example**: `strftime('%Y-%m-%d', now)` returns the current date in ‘YYYY-MM-DD’ format.\
### Creating and Managing Views
- **Create View**:
    SQL
    ```sql
    CREATE VIEW [view_name] AS
    SELECT ROUND(AVG(total), 2) FROM invoice;
    ```
- **Drop View**:
    SQL
    ```sql
    DROP VIEW [view_name];
    ```
### DML Operations
- **Insert**:
    ```sql
    INSERT INTO [table] VALUES (...);
    ```
- **Update**:
    ```sql
    UPDATE "Artist" SET name = "test" WHERE "ArtistId" = 1;
    ```
- **Delete**:
    ```sql
    DELETE FROM "Artist" WHERE "ArtistId" = 1;
    ```
### PostgreSQL Functions
- **CEIL() Function**:
    ```sql
    SELECT CEIL(53.7) AS "Ceil";  -- Output: 54
    SELECT CEIL(-53.7) AS "Ceil"; -- Output: -53
    ```
### Creating Users in MySQL
- **Create User**:
    ```sql
    CREATE USER 'aishwar'@'localhost' IDENTIFIED BY '12345';
    ```
- **Grant Privileges**:
    ```sql
    GRANT ALL PRIVILEGES ON *.* TO 'root'@'localhost' IDENTIFIED BY '2539';
    FLUSH PRIVILEGES;
    ```
1. **Date Formatting with `strftime`**:
    - The `strftime` function allows you to format dates in SQL. It’s particularly useful for converting date values into specific formats.
    - The basic syntax is: `strftime(format, column)`
    - Here are some common format codes:
        - `%Y`: Year (4 digits, e.g., 2024)
        - `%m`: Month (01 to 12)
        - `%d`: Day of the month (01 to 31)
        - `%H`: Hour (00 to 23)
        - `%M`: Minute (00 to 59)
        - `%S`: Second (00 to 59)
    - Example: To get the date in the format ‘YYYY-MM-DD’, you can use:
        ```sql
        SELECT strftime('%Y-%m-%d', your_date_column) AS formatted_date
        FROM your_table;
        ```
    - Remember to use uppercase ‘Y’ for the year.
2. **Creating Views**:
    - Views are virtual tables based on the result of a SELECT query.
    - Example: To create a view named `V_averageTotal` that calculates the rounded average total from an `invoice` table, you can use the following SQL statement:
        ```sql
CREATE VIEW V_averageTotal AS SELECT ROUND(AVG(total), 2) FROM invoice;
        ```