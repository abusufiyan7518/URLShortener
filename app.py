from PIL.SpiderImagePlugin import filename
from flask import Flask, request, redirect, render_template
from models import db, URL
from urllib.parse import urlparse

import string
import random
import qrcode
import os
os.makedirs("static/qr_codes", exist_ok=True)
from sqlalchemy import func

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///urls.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()


# ----------------------------
# Generate Short Code
# ----------------------------

def generate_short_url(length=6):

    characters = string.ascii_letters + string.digits

    return ''.join(
        random.choice(characters)
        for _ in range(length)
    )


# ----------------------------
# Generate QR Code
# ----------------------------

def generate_qr(short_url, filename):
    try:
        qr = qrcode.make(short_url)

        qr_path = os.path.join("static", "qr_codes", filename)

        qr.save(qr_path)

        return qr_path

    except Exception as e:
        print("QR ERROR:", e)
        return None


# ----------------------------
# Home
# ----------------------------

@app.route('/', methods=['GET', 'POST'])
def home():

    short_url = None
    qr_image = None
    error = None

    if request.method == 'POST':

        original_url = request.form['url']

        parsed_url = urlparse(original_url)

        if not all([
            parsed_url.scheme,
            parsed_url.netloc
        ]):

            error = "Please enter a valid URL"

        else:

            code = generate_short_url()

            while URL.query.filter_by(
                short_code=code
            ).first():

                code = generate_short_url()

            new_url = URL(
                original_url=original_url,
                short_code=code
            )

            db.session.add(new_url)
            db.session.commit()

            short_url = request.host_url + code

            filename = f"{code}.png"

            qr_path = generate_qr(short_url, filename)

            if qr_path:
                qr_image = f"qr_codes/{filename}"
            else:
                qr_image = None

    # Analytics (always run)
    recent_urls = URL.query.order_by(
        URL.id.desc()
    ).limit(3).all()

    total_urls = URL.query.count()

    total_clicks = db.session.query(
        func.sum(URL.clicks)
    ).scalar() or 0

    most_popular = URL.query.order_by(
        URL.clicks.desc()
    ).first()

    return render_template(
        'index.html',
        short_url=short_url,
        qr_image=qr_image,
        error=error,
        total_urls=total_urls,
        total_clicks=total_clicks,
        most_popular=most_popular,
        recent_urls=recent_urls
        
)

# ----------------------------
# Redirect Route
# ----------------------------

@app.route('/<short_code>')
def redirect_url(short_code):

    url = URL.query.filter_by(
        short_code=short_code
    ).first()

    if url:

        url.clicks += 1

        db.session.commit()

        return redirect(
            url.original_url
        )

    return "URL Not Found"


# ----------------------------
# History
# ----------------------------

@app.route('/history')
def history():

    urls = URL.query.order_by(
        URL.id.desc()
    ).all()

    return render_template(
        'history.html',
        urls=urls
    )


# ----------------------------
# Delete URL
# ----------------------------

@app.route('/delete/<int:id>')
def delete_url(id):

    url = URL.query.get_or_404(id)

    qr_file = os.path.join(
        'static',
        'qr_codes',
        f'{url.short_code}.png'
    )

    if os.path.exists(qr_file):
        os.remove(qr_file)

    db.session.delete(url)

    db.session.commit()

    return redirect('/history')


if __name__ == '__main__':
    app.run(debug=True)