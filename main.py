from flask import Flask, request

app = Flask(__name__)

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form.get('name')
    email = request.form.get('email')

    print("Name:", name)
    print("Email:", email)

    return f"Thank you {name}, your details have been received!"

if __name__ == '__main__':
    app.run(debug=True)
