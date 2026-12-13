import pymysql
class FavoriteCities:

    def __init__(self, database):
        self.database = database



    def add_favorite(self, city):
        connection = self.database._get_connection()
        cursor = connection.cursor()
        query = 'INSERT INTO favorites (city) VALUES %s ON DUPLICATE KEY UPDATE city = city'
        try:
            cursor.execute(query, (city,))
            connection.commit()
        except pymysql.MySQLError :
            connection.rollback()
            raise
        finally:
            cursor.close()