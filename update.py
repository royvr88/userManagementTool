
def update10():
    print('Update naar v1.0 draaien')
    from database import create_table, updateVersion
    
    versionTable = """CREATE TABLE IF NOT EXISTS version (
                    version text,
                    datum text
    );""" 
    create_table(versionTable)
    updateVersion(1.0)



def update11():
    print('Update naar v1.1 draaien')
    from database import create_table, updateVersion

    matrixTable = """CREATE TABLE IF NOT EXISTS functionmatrix (
                    id text,
                    id_function text,
                    id_app text,
                    sts_rec integer
    );"""     

    create_table(matrixTable)
    updateVersion(1.1)

def update12():
    print('Update naar v1.2 draaien')
    from database import create_connection, updateVersion
    con = create_connection()
    sql = """ALTER TABLE rtapps ADD url text;"""     
    try:
        c = con.cursor()
        c.execute('pragma foreign_keys = ON;')
        c.execute(sql)
        con.commit()
    except Exception as e:
        print(e)
    updateVersion(1.2)


def update13():
    print('Update naar v1.3 draaien')
    from database import create_connection, updateVersion
    con = create_connection()
    sql = """ALTER TABLE rtapps ADD sso text;"""     
    try:
        c = con.cursor()
        c.execute('pragma foreign_keys = ON;')
        c.execute(sql)
        con.commit()
    except Exception as e:
        print(e)
    updateVersion(1.3)    


def update20():
    print('Update naar v2.0 draaien')
    from database import create_connection, updateVersion
    con = create_connection()
    sql = """ALTER TABLE rtapps ADD url_instructie text;"""     
    try:
        c = con.cursor()
        c.execute('pragma foreign_keys = ON;')
        c.execute(sql)
        con.commit()
    except Exception as e:
        print(e)
    updateVersion(2.0)        

def update21():
    print('Update naar v2.1 draaien')
    from database import create_connection, updateVersion
    con = create_connection()
    sqlApps = """ALTER TABLE rtapps ADD cluster text;"""     
    sqlUsers = """ALTER TABLE users ADD cluster text;"""     
    sqlFunctions = """ALTER TABLE rtfunctions ADD cluster text;""" 
    try:
        c = con.cursor()
        c.execute('pragma foreign_keys = ON;')
        c.execute(sqlApps)
        c.execute(sqlUsers)
        c.execute(sqlFunctions)
        con.commit()
        updateVersion(2.1)
    except Exception as e:
        con.rollback()
        print(e)
    