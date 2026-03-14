# Импортируем встроенную библиотеку sqlite3 для работы с бд
import sqlite3

# для подключения к базе данных SQLite 
db_user = sqlite3.connect('students.db')
# cursor() — позволяет выполнять SQL-запросы к базе данных SQLite и получать результаты этих запросов.
cursor_db = db_user.cursor()
# запросы select
# на вывод кол-ва студентов
sql_select1=''' select count(*)  from students;'''
# на вывод имени студентов
sql_select2='''
select FirstName||' '||LastName from Students '''
# execute(sql, parameters) — выполняет один SQL-запрос, может передавать значения через параметры. Поддерживает три стиля привязки параметров: с знаками вопросов (позиционный), с именами и с номерами.
cursor_db.execute(sql_select1)
# fetchall() извлекает все строки результата
results1=cursor_db.fetchall()
# результат возвращается списком
print('кол-во студентов\n',results1[0][0])
# execute(sql, parameters) — выполняет один SQL-запрос, может передавать значения через параметры. Поддерживает три стиля привязки параметров: с знаками вопросов (позиционный), с именами и с номерами.
cursor_db.execute(sql_select2)
# fetchall() извлекает все строки результата
result2=cursor_db.fetchall()
print('--------')
print('Fullname')
# вывод имен студентов циклом, поскольку результат всегда возвращает список
for fullname in result2:
    print(fullname[0])
print('--------')

# запрос на вывод  сколько студентов у каждого преподаветля учаться
sql_select3='''select T.firstname||' '||T.lastname as fullname, count(S.firstname) from Teachers T,Teachers_Subjects TS, Subjects Sub, Achievements A, Students S where T.Id=TS.Teachersid and
 TS.SubjectId=Sub.id and Sub.id=A.SubjectId and A.Studentid=S.id group by fullname;'''
# execute(sql, parameters) — выполняет один SQL-запрос, может передавать значения через параметры. Поддерживает три стиля привязки параметров: с знаками вопросов (позиционный), с именами и с номерами.
cursor_db.execute(sql_select3)

# fetchall() извлекает все строки результата
# результат вернется списком, поэтому для вывода используем цикл
results3=cursor_db.fetchall()
for i in results3:
    print('ФИО Преподавтеля:',i[0])
    print('Кол-во студентов:',i[1])
# close() — закрывает курсор
cursor_db.close()
# close() — закрывает подключение к бд
db_user.close()
cursor_db.close()
db_user.close()