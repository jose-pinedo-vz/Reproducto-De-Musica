import sqlite3

# nombre de la base de datos
nameDB = "app/.configure/songs.sql"


# conexion a la db
def conexionDB() -> object:
    try:
        con = sqlite3.connect(nameDB) # seconcecta a la db, y si no existe la crea
        return con
    except Exception as e:
        print("Error: ", e)
        return None



# existencia de las tablas
def tableExist() -> None:
    con = conexionDB()
    if con == None: return

    try:
        cur = con.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS songs
            (
                id integer primary key,
                name char(256),
                duration float,
                author char(256)
            )
            """)
        con.commit()

    except Exception as e:
        con.Rollback()
        print("Error: ", e)

    finally:
        con.close()
