import pyodbc

server = 'tcp:busbookingserver.database.windows.net,1433'
database = 'busbookingdb'
username = 'busBooking'
password = 'Mridula@2005'
driver = '{ODBC Driver 18 for SQL Server}'

conn_str = (
    f'DRIVER={driver};SERVER={server};DATABASE={database};UID={username};PWD={password};Encrypt=yes;TrustServerCertificate=no;Connection Timeout=30;'
)

conn = pyodbc.connect(conn_str)
cursor = conn.cursor()

def create_tables():
    cursor.execute("""
    IF NOT EXISTS (SELECT * FROM sys.objects WHERE object_id = OBJECT_ID(N'[dbo].[users]') AND type in (N'U'))
    CREATE TABLE users (
        id INT PRIMARY KEY IDENTITY(1,1),
        username NVARCHAR(100) NOT NULL,
        password NVARCHAR(256) NOT NULL,
        email NVARCHAR(255) NOT NULL
    )
    """)

    cursor.execute("""
    IF NOT EXISTS (SELECT * FROM sys.objects WHERE object_id = OBJECT_ID(N'[dbo].[buses]') AND type in (N'U'))
    CREATE TABLE buses (
        id INT PRIMARY KEY IDENTITY(1,1),
        name NVARCHAR(100) NOT NULL,
        source NVARCHAR(100) NOT NULL,
        destination NVARCHAR(100) NOT NULL,
        seats INT NOT NULL,
        available_date DATE NULL
    )
    """)

    cursor.execute("""
    IF NOT EXISTS (SELECT * FROM sys.objects WHERE object_id = OBJECT_ID(N'[dbo].[bookings]') AND type in (N'U'))
    CREATE TABLE bookings (
        id INT PRIMARY KEY IDENTITY(1,1),
        user_id INT FOREIGN KEY REFERENCES users(id),
        bus_id INT FOREIGN KEY REFERENCES buses(id),
        date DATETIME NOT NULL,
        seat_number INT,
        status NVARCHAR(50) NOT NULL
    )
    """)
    conn.commit()


def get_cursor():
    return cursor

def close_conn():
    cursor.close()
    conn.close()

if __name__ == "__main__":
    create_tables()
    close_conn()
