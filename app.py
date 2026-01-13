import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "Cinemax.db"

def connectdb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


# struktur db
def init_db():
    conn = connectdb()
    conn.execute('''CREATE TABLE IF NOT EXISTS cinemax_db (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        Nama VARCHAR(100) NOT NULL,
        Judul VARCHAR(100) NOT NULL,
        Studio INT(100) NOT NULL,
        Tanggal DATE NOT NULL,
        jumlah_tiket INT(100) NOT NULL
        
    )''')
    conn.commit()
    conn.close()


@app.route('/')
def index():
    conn = connectdb()
    Cinemax = conn.execute("SELECT * FROM Cinemax").fetchall()
    conn.close()
    return render_template("index.html", Cinemax=Cinemax)

#add pesanan
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        Nama = request.form['Nama']
        Judul = request.form['Judul']
        Studio = request.form['Studio']
        Tanggal = request.form['Tanggal']
        Jumlah_Tiket = request.form['Jumlah_Tiket']
        conn = connectdb()
        conn.execute("INSERT INTO Cinemax (Nama, Judul, Studio, Tanggal, Jumlah_Tiket) VALUES (?,?,?,?,?)", (Nama, Judul, Studio, Tanggal, Jumlah_Tiket))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template("add.html")


#edit film
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectdb()
    Cinemax = conn.execute("SELECT * FROM Cinemax WHERE id = ?", (id,)).fetchone()
    if not Cinemax:
        return "Film tidak ditemukan", 404

    if request.method == 'POST':
        Nama = request.form['Nama']
        Judul = request.form['Judul']
        Studio = request.form['Studio']
        Tanggal = request.form['Tanggal']
        Jumlah_Tiket = request.form['Jumlah_Tiket']
        conn.execute("INSERT INTO cinemax (Nama, Judul, Studio, Tanggal, Jumlah_Tiket) VALUES (?,?,?,?,?)", (Nama, Judul, Studio, Tanggal, Jumlah_Tiket))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))

    conn.close()
    return render_template("edit.html", Cinemax=Cinemax)

#delete film
@app.route('/delete/<int:id>')
def delete(id):
    conn = connectdb()
    conn.execute("DELETE FROM cinemax WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index.html'))

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=6001, debug=True)
