import mysql.connector as sql
from dotenv import load_dotenv
import os 
load_dotenv()

conn = sql.connect(host=os.getenv("DB_HOST"), 
                   user=os.getenv("DB_USER"), 
                   password=os.getenv("DB_PASSWORD")
                   )

if conn.is_connected():
    print("Successfully connected")

cur = conn.cursor()

print('------------------------------------------------------------')
print('WELCOME TO VM LIBRARY')
print('------------------------------------------------------------')

cur.execute("CREATE DATABASE IF NOT EXISTS library_1")
cur.execute("USE library_1")

cur.execute("CREATE TABLE IF NOT EXISTS available_books( name VARCHAR(30), subject VARCHAR(25), quantity INT)")
cur.execute("CREATE TABLE IF NOT EXISTS issued_books( name VARCHAR(30), subject VARCHAR(30), s_name VARCHAR(30), s_class VARCHAR(30))")
cur.execute("CREATE TABLE IF NOT EXISTS login(user VARCHAR(30), password VARCHAR(30))")
insert_query = "INSERT INTO available_books (name, subject, quantity) VALUES (%s, %s, %s)"
values = [
    ('flamingo', 'english', 20),
    ('python programming', 'computer science', 15),
    ('history of art', 'art', 10),
    ('mysteries of the cosmos', 'science', 25),
    ('whispers in the shadows', 'mystery', 30),
    ('culinary adventures', 'cooking', 12),
    ('echoes of eternity', 'philosophy', 18),
    ('rhythms of the rainforest', 'biology', 22),
    ('cryptic codes', 'cryptography', 8),
    ('brushstrokes of brilliance', 'art', 14),
    ('quantum leap', 'physics', 28),
    ('melodies of the mind', 'psychology', 17),
    ('gardens of the galaxy', 'botany', 23),
    ('understanding the unknown', 'paranormal', 11),
    ('gourmet galaxies', 'astronomy', 16),
    ('beyond the horizon', 'geography', 21),
    ('timeless tales', 'history', 19),
    ('cybernetic serenity', 'technology', 13),
    ('fables of the future', 'futurism', 9),
    ('alchemy of the ancients', 'history', 26),
    ('whirlwind of words', 'language', 24),
    ('taming the tiger', 'zoology', 27),
    ('theatrical escapades', 'drama', 20),
    ('lunar lullabies', 'astronomy', 15),
    ('serendipity in the stars', 'astrology', 10),
    ('mythical mathematics', 'mathematics', 12),
    ('the art of anticipation', 'psychology', 18),
    ('quantum quill', 'physics', 22),
    ('culinary chemistry', 'cooking', 14),
    ('puzzles of the past', 'history', 30),
    ('technological tapestry', 'technology', 25),
    ('harmony of the heart', 'music', 16),
    ('the enigmatic equation', 'mathematics', 19),
    ('symphony of the senses', 'sensory studies', 23),
    ('journey to Jupiter', 'astronomy', 11),
    ('mirrors of the mind', 'psychology', 17),
    ('echoes of enlightenment', 'philosophy', 21),
    ('whispers of the wild', 'wildlife', 13),
    ('keys to the cosmos', 'astronomy', 28),
    ('culinary chronicles', 'cooking', 24),
    ('mystical melodies', 'music', 9),
    ('the quantum quest', 'physics', 20),
    ('artistic alchemy', 'art', 26),
    ('codes and ciphers', 'cryptography', 15),
    ('beneath the surface', 'geology', 14),
    ('flavors of the future', 'culinary', 12),
    ('the language of landscapes', 'geography', 18),
    ('visions of victory', 'history', 22),
    ('serenades in space', 'astronomy', 16),
    ('mindful mathematics', 'mathematics', 10),
    ('culinary constellations', 'cooking', 23),
    ('enchanting equations', 'mathematics', 19),

]
cur.executemany(insert_query, values)

conn.commit()

flag = 0

cur.execute("SELECT * FROM login")
for i in cur:
    flag = 1  # Changed '==' to '=' to set the flag

if flag == 0:
    cur.execute("INSERT INTO login VALUES('user', '123')")
    conn.commit()

while True:
    print("""
1. LOGIN
2. EXIT
""")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        pas = input("Enter password: ")

        cur.execute("SELECT * FROM login")
        for i in cur:
            t_user, t_pass = i

        if pas == t_pass:
            print("Login successful....")
            loop1 = 'n'

            while loop1 == 'n':
                print("""
---------------------------
1. Add new Books
2. Remove any Book
3. Issue Available Book
4. Return Book
5. View Available Books
6. Logout
---------------------------   
""")
                choice = int(input("Enter your choice: "))

                if choice == 1:
                    loop2='y'
                    while loop2=='y':
                        print('Mandatory information to add new book')
                        name=input("Enter book name")
                        subject=input("Enter subject")
                        quan=int(input("Enter quantity"))
                        cur.execute("INSERT INTO available_books values('"+name+"','"+subject+"','"+str(quan)+"')")
                        conn.commit()
                        print("Data inserted successfully....")
                        loop2=input("Do you want to add more books?(y/n)").lower()
                    loop1=input("Do you want to logout?(y/n)").lower()
                elif choice == 2:
                    names=input("Enter book name to remove it")
                    cur.execute("select*from available_books")
                    flag=0
                    for i in cur:
                        t_name,t_subject,t_quan=i
                        if t_name==names:
                            flag=1
                    if flag==1:
                        cur.execute("delete from available_books where name='"+names+"'")
                        conn.commit()
                        print("BOOK REMOVED....")
                    else:
                        print("Wrong book name")
                elif choice == 3:
                    names=input("Enter book name")
                    s_name=input("Enter Student name")
                    s_class=input("Enter Student Class")
                    cur.execute("select*from available_books where name='"+names+"'")
                    flag=0
                    for i in cur:
                        t_name,t_subject,t_quan=i
                        flag=1
                    quan= t_quan-1    
                    if flag==1:
                        if t_quan>=0:
                            cur.execute("insert into issued_books values('"+names+"','"+t_subject+"','"+s_name+"','"+s_class+"')")
                            cur.execute("update available_books set quantity='"+str(quan)+"'")
                            conn.commit()
                            print("Successfully issued....")
                        else:
                            print("Invalid input....")
                    else:
                        print("Book unavailable....")


                elif choice == 4:
                    names = input("Enter Book name")
                    s_name = input("Enter student name")
                    s_class = input("Enter student class")
                    cur.execute("select * from issued_books")
                    flag = 0

                    for i in cur:
                        t_name, t_subject, t_s_name, t_s_class = i
                        if t_name == names and t_s_name == s_name and t_s_class == s_class:
                            flag = 1

                    if flag == 1:
                        cur.execute("select * from available_books where name='" + names + "'")
                        for i in cur:
                            t_name, t_subject, t_quan = i
                            quan = t_quan + 1
                        cur.execute("delete from issued_books where name='" + names + "' and s_class='" + s_class + "'")
                        cur.execute("update  available_books set quantity='" + str(quan) + "'")
                        conn.commit()
                        print("Book returned...")
                    else:
                        print("Book not issued yet")


                elif choice == 5:
                    cur.execute("select*from available_books")
                    print("|NAME|SUBJECT|QUANTITY|")
                    for i in cur:
                        a,b,c=i
                        print(f"{a}|{b}|{c}")
                elif choice == 6:
                    break
        else:
            print("Wrong password....")

    elif choice == 2:
        break

# Close the connection
conn.close()
