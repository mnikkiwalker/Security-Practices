import pyodbc as pyo

class BusinessLayer:

    def __init__(self):
        self.server = None
        self.database = None
        # self.username = None
        # self.password = None

    def _connection(self):
        connection = pyo.connect(
            r"DRIVER={ODBC Driver 17 for SQL Server};"
            "Encrypt=yes;" #added encryption for network security during login
            "Trusted_connection=yes;"         
            ).cursor()
        
        return connection

    def validateLogin(self):

        try:
            cursor = self._connection()

            print("Connection parameters accepted")
            print("Connection established")

            cursor.close()
            print("Connection closed")

            message = "Connection successful"

            return message

        except Exception as e:
            print("Connection failed")
            message = f"Connection failed: {e}"
            try:
                cursor.close()
            except:
                pass
            return message

    # function to display number of rows on table A
    def numberOfRowsA(self):

        try:
            cursor = self._connection
            data = cursor.execute("select count(*) from IN450.dbo.IN450A")
            dataOutput = data.fetchone()[0]
            cursor.close()

            return dataOutput

        except Exception as e:
            print(f"Database Error: {e}")
            message = f"Database Error: {str(e)}"
            try:
                cursor.close()
            except:
                pass
            return message
                
    # function to display list of names on table B
    def listNamesB(self):

        try:
            cursor = self._connection()
            data = cursor.execute("select first_name+' '+last_name from IN450.dbo.IN450B")
            fetchedData = data.fetchall()
            cursor.close()

            nameList = []
            successStatus = True

            for name in fetchedData:
                nameList.append(name[0])

            return nameList, successStatus

        except Exception as e:
            print(f"Database Error: {e}")
            message = f"Database Error: {str(e)}"
            successStatus = False

            try:
                cursor.close()
            except:
                pass
            return message, successStatus
    

        # function to display number of rows on table C
    def numberOfRowsC(self):

        try:
            cursor = self._connection()
            data = cursor.execute("select count(*) from IN450.dbo.IN450C")
            dataOutput = data.fetchone()[0]
            cursor.close()

            return dataOutput

        except Exception as e:
            print(f"Database Error: {e}")
            message = f"Database Error: {str(e)}"
            try:
                cursor.close()
            except:
                pass
            return message

# Used to test funcionality
# bl = BusinessLayer()
# print(bl.numberOfRowsA())

# bl2 = BusinessLayer()
# print(bl2.listNamesB())

