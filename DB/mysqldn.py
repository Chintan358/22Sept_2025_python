import mysql.connector as sql

con = sql.connect(
    host="localhost",
    port=3306,
    user="root",
    password="root",
    database="python_gui"
)
# print(con.is_connected())
cursor = con.cursor()

# cursor.execute("create database python_gui")

# qry = "create table user(id int primary key auto_increment,name varchar(20),email varchar(50))"
# cursor.execute(qry)


# qry = "insert into user values(0,'krishana','krishna@gmial.com')"
# cursor.execute(qry)
# con.commit()

# qry = "insert into user values(%s,%s,%s)"
# val = (0,'Qaid','qaid@gmail.com')
# cursor.execute(qry,val)
# con.commit()

# qry = "update user set email=%s where id=%s"
# val = ("q@gmail.com",3)
# cursor.execute(qry,val)
# con.commit()
 

# qry = "delete from user where id=%s"
# val = (3,)
# cursor.execute(qry,val)
# con.commit()

# qry = "select * from user"
# cursor.execute(qry)
# data = cursor.fetchall()
# print(data)