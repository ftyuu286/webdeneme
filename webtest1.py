from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', isim='İntizam')

@app.route('/selamla', methods=['POST'])
def selamla():
    isim = request.form['kullanici_adi']

    baglanti = sqlite3.connect('veritabani.db')
    cursor = baglanti.cursor()
    cursor.execute('INSERT INTO ziyaretciler (isim) VALUES (?)',(isim,))
    baglanti.commit()
    baglanti.close()

    return render_template('selamla.html', kullanici_adi=isim)

@app.route('/ziyaretciler')
def ziyaretciler():
    baglanti = sqlite3.connect('veritabani.db')
    cursor = baglanti.cursor()
    cursor.execute('SELECT isim FROM ziyaretciler')
    tum_isimler = cursor.fetchall()
    baglanti.close()
    return render_template('ziyaretciler.html', isimler=tum_isimler)

if __name__=='__main__':
    app.run(debug=True)
