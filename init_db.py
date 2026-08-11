import sqlite3

baglanti = sqlite3.connect('veritabani.db')
cursor = baglanti.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS ziyaretciler ( 
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    isim TEXT NOT NULL
    )
''')

baglanti.commit()
baglanti.close()
print("veritabani oluşturuldu")
