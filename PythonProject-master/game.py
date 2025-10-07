
import mysql.connector
from mysql.connector import connection
connection = mysql.connector.connect(
         host='127.0.0.1',
         port= 3306,
         database='demogame',
         user='root',
         password='Ilovelions1994$',
         autocommit=True
         )

from Intro import show_intro

# ***** Intro function. The creation from Hung *****
def flight_game():
    sql = "select id, name, code from goals"
    cursor = connection.cursor()
    cursor.execute(sql)
    result = cursor.fetchall()
    for name,id,code in result:
        print(f'{name}:\n{code}')
    cursor.close()
    connection.close()
#show_intro()
#flight_game()

# ****** This function works in a way to provide a random list of airports for player to play with ******
def airports_in_game():
    sql = "SELECT ident, name, municipality FROM airport WHERE TYPE = 'large_airport' AND continent = 'EU' ORDER BY Rand() LIMIT;"
    cursor = connection.cursor(dictionary=True)
    cursor.execute(sql)
    result = cursor.fetchall()
    return result
airports_in_game()

# ****** Function to define the goals of the game. ******
def getting_goals():
    sql = "SELECT * FROM goals;"
    cursor = connection.cursor(dictionary=True)
    cursor.execute(sql)
    result = cursor.fetchall()
    return result

player_name = input("Enter Your name: ")
# *** function created to start the game with player's name and location AND etc ******
def create_new_game(player_name, current_airport):
    sql = f"INSERT INTO game (screen_name, location) VALUES ({player_name}, %s)"
    cursor = connection.cursor(dictionary=True)
    cursor.execute(sql,(player_name, current_airport))
create_new_game()
airports_in_game()
    goals = getting_goals()
    goal_list = []
    for goal in goals:




# ****** Function to define the goals of the game. ******
