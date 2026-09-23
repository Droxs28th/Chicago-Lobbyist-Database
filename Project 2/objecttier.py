#
# objecttier
#
# Builds Lobbyist-related objects from data retrieved through 
# the data tier.
#
# Original author: Ellen Kidane
#
import datatier


##################################################################
#
# Lobbyist:
#
# Constructor(...)
# Properties:
#   Lobbyist_ID: int
#   First_Name: string
#   Last_Name: string
#   Phone: string
#
class Lobbyist:
   def __init__(self, lobbyist_id, first_name, last_name, phone):
      self._Lobbyist_ID = lobbyist_id
      self._First_Name = first_name
      self._Last_Name = last_name
      self._Phone = phone

   @property
   def Lobbyist_ID(self):
      return self._Lobbyist_ID

   @property
   def First_Name(self):
      return self._First_Name

   @property
   def Last_Name(self):
      return self._Last_Name

   @property
   def Phone(self):
      return self._Phone

##################################################################
#
# LobbyistDetails:
#
# Constructor(...)
# Properties:
#   Lobbyist_ID: int
#   Salutation: string
#   First_Name: string
#   Middle_Initial: string
#   Last_Name: string
#   Suffix: string
#   Address_1: string
#   Address_2: string
#   City: string
#   State_Initial: string
#   Zip_Code: string
#   Country: string
#   Email: string
#   Phone: string
#   Fax: string
#   Years_Registered: list of years
#   Employers: list of employer names
#   Total_Compensation: float
#
class LobbyistDetails:
   def __init__(self, lobbyist_id, salutation, first_name, middle_initial,
                last_name, suffix, address_1, address_2, city, state_initial,
                zip_code, country, email, phone, fax, years_registered,
                employers, total_compensation):
      self._Lobbyist_ID = lobbyist_id
      self._Salutation = salutation
      self._First_Name = first_name
      self._Middle_Initial = middle_initial
      self._Last_Name = last_name
      self._Suffix = suffix
      self._Address_1 = address_1
      self._Address_2 = address_2
      self._City = city
      self._State_Initial = state_initial
      self._Zip_Code = zip_code
      self._Country = country
      self._Email = email
      self._Phone = phone
      self._Fax = fax
      self._Years_Registered = years_registered
      self._Employers = employers
      self._Total_Compensation = total_compensation

   @property
   def Lobbyist_ID(self):
      return self._Lobbyist_ID

   @property
   def Salutation(self):
      return self._Salutation

   @property
   def First_Name(self):
      return self._First_Name

   @property
   def Middle_Initial(self):
      return self._Middle_Initial

   @property
   def Last_Name(self):
      return self._Last_Name

   @property
   def Suffix(self):
      return self._Suffix

   @property
   def Address_1(self):
      return self._Address_1

   @property
   def Address_2(self):
      return self._Address_2

   @property
   def City(self):
      return self._City

   @property
   def State_Initial(self):
      return self._State_Initial

   @property
   def Zip_Code(self):
      return self._Zip_Code

   @property
   def Country(self):
      return self._Country

   @property
   def Email(self):
      return self._Email

   @property
   def Phone(self):
      return self._Phone

   @property
   def Fax(self):
      return self._Fax

   @property
   def Years_Registered(self):
      return self._Years_Registered

   @property
   def Employers(self):
      return self._Employers

   @property
   def Total_Compensation(self):
      return self._Total_Compensation



##################################################################
#
# LobbyistClients:
#
# Constructor(...)
# Properties:
#   Lobbyist_ID: int
#   First_Name: string
#   Last_Name: string
#   Phone: string
#   Total_Compensation: float
#   Clients: list of clients
#
class LobbyistClients:
   def __init__(self, lobbyist_id, first_name, last_name, phone,
                total_compensation, clients):
      self._Lobbyist_ID = lobbyist_id
      self._First_Name = first_name
      self._Last_Name = last_name
      self._Phone = phone
      self._Total_Compensation = total_compensation
      self._Clients = clients

   @property
   def Lobbyist_ID(self):
      return self._Lobbyist_ID

   @property
   def First_Name(self):
      return self._First_Name

   @property
   def Last_Name(self):
      return self._Last_Name

   @property
   def Phone(self):
      return self._Phone

   @property
   def Total_Compensation(self):
      return self._Total_Compensation

   @property
   def Clients(self):
      return self._Clients


##################################################################
# 
# num_lobbyists:
#
# Returns: number of lobbyists in the database
#           If an error occurs, the function returns -1
#
def num_lobbyists(dbConn):
   row = datatier.select_one_row(dbConn, "SELECT COUNT(*) FROM LobbyistInfo")
   if row is None:
      return -1
   return row[0]


##################################################################
# 
# num_employers:
#
# Returns: number of employers in the database
#           If an error occurs, the function returns -1
#
def num_employers(dbConn):
   row = datatier.select_one_row(dbConn, "SELECT COUNT(*) FROM EmployerInfo")
   if row is None:
      return -1
   return row[0]

##################################################################
# 
# num_clients:
#
# Returns: number of clients in the database
#           If an error occurs, the function returns -1
#
def num_clients(dbConn):
   row = datatier.select_one_row(dbConn, "SELECT COUNT(*) FROM ClientInfo")
   if row is None:
      return -1
   return row[0]


##################################################################
#
# get_lobbyists:
#
# gets and returns all lobbyists whose first or last name are "like"
# the pattern. Patterns are based on SQL, which allow the _ and % 
# wildcards.
#
# Returns: list of lobbyists in ascending order by ID; 
#          an empty list means the query did not retrieve
#          any data (or an internal error occurred, in
#          which case an error msg is already output).
#
def get_lobbyists(dbConn, pattern):
   sql = """SELECT Lobbyist_ID, First_Name, Last_Name, Phone
            FROM LobbyistInfo
            WHERE First_Name LIKE ? OR Last_Name LIKE ?
            ORDER BY Lobbyist_ID ASC"""
   rows = datatier.select_n_rows(dbConn, sql, [pattern, pattern])
   if rows is None:
      return []
   result = []
   for r in rows:
      lobbyist = Lobbyist(r[0], r[1], r[2], r[3])
      result.append(lobbyist)
   return result


##################################################################
#
# get_lobbyist_details:
#
# gets and returns details about the given lobbyist
# the lobbyist id is passed as a parameter
#
# Returns: if the search was successful, a LobbyistDetails object
#          is returned. If the search did not find a matching
#          lobbyist, None is returned; note that None is also 
#          returned if an internal error occurred (in which
#          case an error msg is already output).
#
def get_lobbyist_details(dbConn, lobbyist_id):
   sql = """SELECT Lobbyist_ID, Salutation, First_Name, Middle_Initial,
                   Last_Name, Suffix, Address_1, Address_2, City,
                   State_Initial, ZipCode, Country, Email, Phone, Fax
            FROM LobbyistInfo
            WHERE Lobbyist_ID = ?"""
   row = datatier.select_one_row(dbConn, sql, [lobbyist_id])
   if row is None or row == ():
      return None

   # Years registered
   years_sql = """SELECT Year 
               FROM LobbyistYears 
               WHERE Lobbyist_ID = ? 
               ORDER BY Year ASC"""
   years_rows = datatier.select_n_rows(dbConn, years_sql, [lobbyist_id])
   years = []
   for r in years_rows:
      years.append(r[0])

   # Employers
   emp_sql = "SELECT DISTINCT Employer_Name FROM EmployerInfo WHERE Employer_ID IN (SELECT Employer_ID FROM LobbyistAndEmployer WHERE Lobbyist_ID = ?) ORDER BY Employer_Name ASC"
   emp_rows = datatier.select_n_rows(dbConn, emp_sql, [lobbyist_id])
   employers = []
   for r in emp_rows:
      employers.append(r[0])

   # Total compensation
      comp_sql = "SELECT SUM(Compensation_Amount) FROM Compensation WHERE Lobbyist_ID = ?"
   comp_row = datatier.select_one_row(dbConn, comp_sql, [lobbyist_id])
   if comp_row is None or comp_row[0] is None:
      total_comp = 0.0
   else:
      total_comp = comp_row[0]

   return LobbyistDetails(
      row[0], row[1], row[2], row[3], row[4], row[5],
      row[6], row[7], row[8], row[9], row[10], row[11],
      row[12], row[13], row[14],
      years, employers, total_comp
   )
         

##################################################################
#
# get_top_N_lobbyists:
#
# gets and returns the top N lobbyists based on their total 
# compensation, given a particular year
#
# Returns: returns a list of 0 or more LobbyistClients objects;
#          the list could be empty if the year is invalid. 
#          An empty list is also returned if an internal error 
#          occurs (in which case an error msg is already output).
#
def get_top_N_lobbyists(dbConn, N, year):
   sql = "SELECT DISTINCT LobbyistInfo.Lobbyist_ID, First_Name, Last_Name, Phone, SUM(Compensation_Amount) AS Total_Compensation FROM LobbyistInfo JOIN Compensation ON LobbyistInfo.Lobbyist_ID = Compensation.Lobbyist_ID WHERE strftime('%Y', Period_End) = ? GROUP BY LobbyistInfo.Lobbyist_ID ORDER BY Total_Compensation DESC LIMIT ?"
   rows = datatier.select_n_rows(dbConn, sql, [str(year), N])
   if rows is None:
      return []

   result = []
   for r in rows:
      lobbyist_id = r[0]

      # Get clients for this lobbyist in the given year
      clients_sql = "SELECT ClientInfo.Client_Name FROM ClientInfo JOIN Compensation ON ClientInfo.Client_ID = Compensation.Client_ID WHERE Compensation.Lobbyist_ID = ? AND strftime('%Y', Compensation.Period_End) = ? GROUP BY Compensation.Client_ID ORDER BY ClientInfo.Client_Name ASC"
      client_rows = datatier.select_n_rows(dbConn, clients_sql, [lobbyist_id, str(year)])
      clients = [c[0] for c in client_rows] if client_rows else []

      result.append(LobbyistClients(lobbyist_id, r[1], r[2], r[3], r[4], clients))

   return result


##################################################################
#
# add_lobbyist_year:
#
# Inserts the given year into the database for the given lobbyist.
# It is considered an ßerror if the lobbyist does not exist (see below), 
# and the year is not inserted.
#
# Returns: 1 if the year was successfully added,
#          0 if not (e.g. if the lobbyist does not exist, or if
#          an internal error occurred).
#
def add_lobbyist_year(dbConn, lobbyist_id, year):
   # Check lobbyist exists
   check_sql = "SELECT Lobbyist_ID FROM LobbyistInfo WHERE Lobbyist_ID = ?"
   row = datatier.select_one_row(dbConn, check_sql, [lobbyist_id])
   if row is None or row == ():
      return 0

   insert_sql = "INSERT INTO LobbyistYears (Lobbyist_ID, Year) VALUES (?, ?)"
   result = datatier.perform_action(dbConn, insert_sql, [lobbyist_id, year])
   if result == -1 or result == 0:
      return 0
   return 1


##################################################################
#
# set_salutation:
#
# Sets the salutation for the given lobbyist.
# If the lobbyist already has a salutation, it will be replaced by
# this new value. Passing a salutation of "" effectively 
# deletes the existing salutation. It is considered an error
# if the lobbyist does not exist (see below), and the salutation
# is not set.
#
# Returns: 1 if the salutation was successfully set,
#          0 if not (e.g. if the lobbyist does not exist, or if
#          an internal error occurred).
#
def set_salutation(dbConn, lobbyist_id, salutation):
   # Check lobbyist exists
   check_sql = "SELECT Lobbyist_ID FROM LobbyistInfo WHERE Lobbyist_ID = ?"
   row = datatier.select_one_row(dbConn, check_sql, [lobbyist_id])
   if row is None or row == ():
      return 0

   update_sql = "UPDATE LobbyistInfo SET Salutation = ? WHERE Lobbyist_ID = ?"
   result = datatier.perform_action(dbConn, update_sql, [salutation, lobbyist_id])
   if result == -1 or result == 0:
      return 0
   return 1