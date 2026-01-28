from flask import Flask, render_template, request
import qrcode
import os

app = Flask(__name__)

# Folder to store generated QR codes
QR_FOLDER = "static/qr_codes"
os.makedirs(QR_FOLDER, exist_ok=True)

def create_qr(data, filename):
    qr = qrcode.QRCode(
        version=1,
        box_size=10,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(filename)

@app.route("/", methods=["GET", "POST"])
def index():
    qr_image = None

    if request.method == "POST":
        data = request.form["data"]
        qr_path = os.path.join(QR_FOLDER, "qr.png")

        create_qr(data, qr_path)
        qr_image = qr_path

    return render_template("index.html", qr_image=qr_image)

if __name__ == "__main__":
    app.run(debug=True)
