import psycopg2
import os

DATABASE_URL = os.environ.get('DATABASE_URL')

baglanti = psycopg2.connect(DATABASE_URL)
cursor = baglanti.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS ziyaretciler (
        id SERIAL PRIMARY KEY,
        isim TEXT NOT NULL
    )
''')

baglanti.commit()
cursor.close()
baglanti.close()
print("Veritabanı oluşturuldu.")
