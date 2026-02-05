from flask import Flask, request, jsonify, render_template_string, redirect, url_for
from email_service import send_email

app = Flask(__name__)

HTML_FORM = """
<!doctype html>
<html>
<head>
    <title>Email Sender</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f4f6f8;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
        }
        .card {
            background: #fff;
            padding: 25px;
            width: 380px;
            border-radius: 8px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        }
        h2 {
            text-align: center;
            margin-bottom: 20px;
        }
        input, textarea {
            width: 100%;
            padding: 10px;
            margin-bottom: 12px;
            border: 1px solid #ccc;
            border-radius: 5px;
        }
        textarea {
            resize: none;
            height: 90px;
        }
        button {
            width: 100%;
            padding: 10px;
            background: #007bff;
            border: none;
            color: white;
            border-radius: 5px;
            cursor: pointer;
        }
        button:hover {
            background: #0056b3;
        }
        .success {
            margin-top: 15px;
            padding: 10px;
            background: #e6fffa;
            color: #065f46;
            border-left: 4px solid #10b981;
        }
    </style>
</head>
<body>
    <div class="card">
        <h2>Send Email</h2>

        <form method="post">
            <input type="email" name="email" placeholder="Recipient Email" required>
            <input type="text" name="subject" placeholder="Subject" required>
            <textarea name="message" placeholder="Message" required></textarea>
            <button type="submit">Send Email</button>
        </form>

        
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def send_mail():
    if request.method == "POST":
        email = request.form["email"]
        subject = request.form["subject"]
        message = request.form["message"]

        html = f"<h3>{subject}</h3><p>{message}</p>"

        send_email(email, subject, html)

        
        return redirect(url_for("send_mail", success=1))

    success = request.args.get("success")
    return render_template_string(HTML_FORM, success=success)


@app.route("/api/send-email", methods=["POST"])
def send_email_api():
    data = request.json

    if send_email(
        data["email"],
        data["subject"],
        f"<p>{data['message']}</p>"
    ):
        return jsonify({"message": "Email sent"}), 200

    return jsonify({"error": "Failed to send email"}), 500

if __name__ == "__main__":
    app.run(debug=True)