import pymysql

host = "127.0.0.1"
user = "root"
password = ""
port = 3306
db = "copyer"
charset = "utf8mb4"

connect = pymysql.connect(host=host, user=user, password=password, port=port, db=db, charset=charset)
def query():
    try:
        with connect.cursor() as cursor:
            sql = "SELECT * FROM `tag`"
            cursor.execute(sql)
            row = cursor.fetchone()
            while row:
                print(row)
                row = cursor.fetchone()
    except Exception as e:
        print(e)

if __name__ == '__main__':
    query()