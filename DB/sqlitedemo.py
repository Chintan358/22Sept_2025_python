import sqlite3 as sql

con = sql.connect("mydb.db")

# qry = "create table student(id int primary key, name varchar(20),email varchar(50))"

# qry = "insert into student values(3,'Krishna','krishna@gmail.com')"

# qry = "update student set email='k@yahoo.com' where id=3"

# qry = "delete from student where id=3"
# con.execute(qry)
# con.commit()

# cursor = con.execute("select * from student")
# data = cursor.fetchmany(2)
# print(data)