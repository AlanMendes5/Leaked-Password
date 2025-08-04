from flask import Flask, request, render_template, jsonify
import hashlib
import requests
app = Flask(__name__)

@app.route('/')
def index():
    return render_template("index.html")

@app.route('/verify')
def verify():
    password = request.args.get('password')

    password = hashlib.sha1(password.encode()).hexdigest()
    prefix = password[:5]
    suffix = password[5:]

    res = requests.get(f"https://api.pwnedpasswords.com/range/{prefix}")

    if res.status_code != 200:
        return jsonify({})

    lines = res.text.splitlines()

    for line in lines:
        hash_suffix, count = line.split(':')
        if hash_suffix == suffix.upper():
            print(count)
            return jsonify(
                {"count": int(count)}
                           )

    print("No match")
    return jsonify(
        {"count": 0}
    )

if __name__ == '__main__':
    app.run(debug=True)