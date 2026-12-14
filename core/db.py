import pymysql

class Database:
    def __init__(self):
        self.__connection = pymysql.connect(
            host='localhost',
            user='root',
            password='123456',
            database='weather forecast',
            port=8888,
            cursorclass=pymysql.cursors.DictCursor
        )

    def _get_connection(self):
        return self.__connection


    def save_search(self, search_information):
        city = search_information['city']
        temperature = search_information['temperature']
        description = search_information['description']
        time_of_search = search_information['time_of_search']
        cursor = self._get_connection().cursor()
        query = 'INSERT INTO forecast (city, temperature, description, time_of_search) VALUES (%s, %s, %s, %s)'
        try :
            cursor.execute(query, args=(city, temperature, description, time_of_search))
            self._get_connection().commit()
        except pymysql.MySQLError:
            self._get_connection().rollback()
            raise
        finally:
            cursor.close()

    def get_all_searches(self):
        cursor = self._get_connection().cursor()
        query = 'SELECT * FROM forecast ORDER BY time_of_search DESC LIMIT 20'

        try:
            cursor.execute(query)
            return cursor.fetchall()
        except pymysql.MySQLError as error:
            print(f'Database error: {error}')
            return []
        finally:
            cursor.close()

    def get_most_searched_city(self):
        cursor = self._get_connection().cursor()
        query = 'SELECT city, COUNT(*) AS searches FROM forecast GROUP BY city ORDER BY searches DESC limit 1'

        try:
            cursor.execute(query)
            return cursor.fetchone()
        finally :
            cursor.close()


    def get_highest_recorded_temperature(self):
        query = 'SELECT city, temperature FROM forecast ORDER BY temperature DESC LIMIT 1'
        cursor = self._get_connection().cursor()
        try:
            cursor.execute(query)
            return cursor.fetchone()
        finally :
            cursor.close()

    def add_favorite_city(self, city):
        cursor = self._get_connection().cursor()
        query = 'INSERT INTO favorites (city) VALUES (%s) ON DUPLICATE KEY UPDATE city = city'
        try:
            cursor.execute(query, (city,))
            self._get_connection().commit()
        except pymysql.MySQLError:
            self._get_connection().rollback()
            raise
        finally:
            cursor.close()

    def get_favorite_cities(self):
        cursor = self._get_connection().cursor()
        query = 'SELECT city FROM favorites ORDER BY created_at DESC'
        try:
            cursor.execute(query)
            return cursor.fetchall()
        finally:
            cursor.close()