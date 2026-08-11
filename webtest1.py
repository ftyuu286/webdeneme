from flask import Flask, render_template, request
import psycopg2
import os

app = Flask(__name__)

DATABASE_URL = os.environ.get('DATABASE_URL')

def baglan():
    return psycopg2.connect(DATABASE_URL)

@app.route('/')
def home():
    return render_template('index.html', isim='Alp')

@app.route('/selamla', methods=['POST'])
def selamla():
    isim = request.form['kullanici_adi']

    baglanti = baglan()
    cursor = baglanti.cursor()
    cursor.execute('INSERT INTO ziyaretciler (isim) VALUES (%s)', (isim,))
    baglanti.commit()
    cursor.close()
    baglanti.close()

    return render_template('selamla.html', kullanici_adi=isim)

@app.route('/ziyaretciler')
def ziyaretciler():
    baglanti = baglan()
    cursor = baglanti.cursor()
    cursor.execute('SELECT isim FROM ziyaretciler')
    tum_isimler = cursor.fetchall()
    cursor.close()
    baglanti.close()
    return render_template('ziyaretciler.html', isimler=tum_isimler)

if __name__ == '__main__':
    app.run(debug=True)
