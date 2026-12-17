from flask import Flask, render_template, request
from urllib.parse import quote
import qrcode
import io
import base64

app = Flask(__name__)

# apni dukaan ki detail yahan likho
shop_name = "Meri Dukaan"
upi_id = "apni-upi-id"


@app.route("/", methods=["GET", "POST"])
def home():
    qr_image = ""
    amount = ""
    error = ""

    if request.method == "POST":
        amount = request.form["amount"]

        if "@" not in upi_id:
            error = "app.py mein apni UPI ID daalo"
        elif not amount.isdigit() or int(amount) <= 0:
            error = "Sahi amount likho"
        else:
            link = "upi://pay?pa=" + upi_id + "&pn=" + quote(shop_name) + "&am=" + amount + "&cu=INR"
            img = qrcode.make(link)
            buffer = io.BytesIO()
            img.save(buffer, format="PNG")
            qr_image = base64.b64encode(buffer.getvalue()).decode()

    return render_template("index.html", shop_name=shop_name, amount=amount,
                           qr_image=qr_image, error=error)


if __name__ == "__main__":
    app.run(debug=True)
