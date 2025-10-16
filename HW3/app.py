from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/registration')
def registration():
    return render_template('index.html')

@app.route('/output', methods=['POST', 'GET'])
def output():
    if request.method == "POST":
        fname = request.form['firstname']
        lname = request.form['lastname']
        sex = request.form['sex']
        cs = request.form['cs']
        loc = request.form['location']
    elif request.method == "GET":
        fname = request.args.get('firstname')
        lname = request.args.get('lastname')
        sex = request.args.get('sex')
        cs = request.args.get('cs')
        loc = request.args.get('location')
    return render_template('output.html', fname=fname, lname=lname, sex=sex, cs=cs, loc=loc)

if __name__ == '__main__':
    app.run(debug=True)