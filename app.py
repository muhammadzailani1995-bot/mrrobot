from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route('/')
def index():
    lang = request.args.get('lang', 'bm')
    return render_template('index.html', lang=lang)

@app.route('/contact', methods=['POST'])
def contact():
    voucher = request.form.get('voucher')
    phone = "01171213783"
    msg = f"Saya berminat dengan {voucher}" if request.form.get('lang') == 'bm' else f"I want the {voucher}"
    return redirect(f"https://wa.me/6{phone}?text={msg}")

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
