from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__, template_folder='templates')

# Palindromik sayı kontrol fonksiyonu
def is_palindrome(n):
    return str(n) == str(n)[::-1]

# Ana sayfa
@app.route('/', methods=['GET', 'POST'])
def index():
    return render_template('index.html')

# Sonuç sayfası
@app.route('/sonuc', methods=['POST'])
def sonuc():
    try:
        number = int(request.form['number'])
        # 6 haneli sayı kontrolü
        if 100000 <= number <= 999999:
            palindromes = [n for n in range(1, number) if is_palindrome(n)]
            return render_template('sonuc.html', palindromes=palindromes, number=number)
        else:
            return redirect(url_for('hata'))
    except ValueError:
        return redirect(url_for('hata'))

# Hata sayfası
@app.route('/hata')
def hata():
    return render_template('hata.html')

if __name__ == '__main__':
    app.run(debug=True)