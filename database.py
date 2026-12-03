import sqlite3


def create_table():

    conn = sqlite3.connect(
        "learner.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS learners(

        learner_id TEXT PRIMARY KEY,
        name TEXT,
        programme TEXT,
        mark INTEGER,
        learner_type TEXT,
        status TEXT,
        fee REAL,
        registered_on TEXT

    )
    """)

    conn.commit()
    conn.close()
 
#INSERT    
def insert_learner(
    learner_id,
    name,
    programme,
    mark,
    learner_type,
    status,
    fee,
    registered_on
):

    conn = sqlite3.connect(
        "learner.db"
    )

    cursor = conn.cursor()

    try:

        cursor.execute("""
        INSERT OR IGNORE INTO learners
        VALUES(?,?,?,?,?,?,?,?)
        """,
        (
            learner_id,
            name,
            programme,
            mark,
            learner_type,
            status,
            fee,
            registered_on
        ))

        conn.commit()

    except Exception:

        conn.rollback()

    finally:

        conn.close()  
  
#SELECT    
def get_all_learners():

    conn = sqlite3.connect(
        "learner.db"
    )

    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM learners"
    )

    rows = cursor.fetchall()

    conn.close()

    return rows 

#UPDATE
def update_mark(
    learner_id,
    new_mark
):

    conn = sqlite3.connect(
        "learner.db"
    )

    cursor = conn.cursor()

    try:

        cursor.execute("""
        UPDATE learners
        SET mark = ?
        WHERE learner_id = ?
        """,
        (
            new_mark,
            learner_id
        ))

        conn.commit()

    except:

        conn.rollback()

    finally:

        conn.close()
        
#DELETE
def delete_learner(
    learner_id
):

    conn = sqlite3.connect(
        "learner.db"
    )

    cursor = conn.cursor()

    try:

        cursor.execute("""
        DELETE FROM learners
        WHERE learner_id = ?
        """,
        (learner_id,)
        )

        conn.commit()

    except:

        conn.rollback()

    finally:

        conn.close()
        
def test_rollback():

    conn = sqlite3.connect(
        "learner.db"
    )

    cursor = conn.cursor()

    try:

        cursor.execute("""
        INSERT INTO learners
        VALUES(
        NULL,NULL,NULL,NULL,
        NULL,NULL,NULL,NULL
        )
        """)

        conn.commit()

    except Exception as error:

        print(
            "Transaction rolled back"
        )

        conn.rollback()

    finally:

        conn.close()
        
        
def add_record():
    pass

def get_learner_by_id():
    pass

def update_learner_mark():
    pass

def delete_record():
    pass

def get_all_records():
    pass     
        
                