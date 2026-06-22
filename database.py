import psycopg

def get_connection():

    # is this a pool ? 
    return psycopg.connect(
        host="db",
        port=5432,
        dbname="tinyurl",
        user="postgres",
        password="postgres"
    )