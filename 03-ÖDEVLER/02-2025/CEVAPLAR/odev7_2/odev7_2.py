from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = 'gizli_anahtar'

def is_palindrome(n):
    return str(n) == str(n)[::-1]

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/submit', methods=['POST'])
def submit():
    number = request.form.get("number", "")
    if not number.isdigit() or len(number) != 6:
        return redirect(url_for("hata"))

    number = int(number)
    palindromes = [i for i in range(number) if is_palindrome(i)]
    
   
    session['number'] = number
    session['palindromes'] = palindromes
    return redirect(url_for("sonuc"))

@app.route('/sonuc')
def sonuc():
    number = session.get('number')
    palindromes = session.get('palindromes')
    if number is None or palindromes is None:
        return redirect(url_for("index"))
    return render_template("sonuc.html", number=number, palindromes=palindromes)

@app.route('/hata')
def hata():
    return render_template("hata.html")

if __name__ == '__main__':
    app.run(debug=True)
