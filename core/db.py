import pymysql

import constants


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