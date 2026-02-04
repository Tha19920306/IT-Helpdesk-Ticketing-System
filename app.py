from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

tickets = []

@app.route('/')
def dashboard():
    return render_template('dashboard.html', tickets=tickets)

@app.route('/create', methods=['GET', 'POST'])
def create_ticket():
    if request.method == 'POST':
        ticket = {
            'title': request.form['title'],
            'priority': request.form['priority'],
            'status': 'Open'
        }
        tickets.append(ticket)
        return redirect(url_for('dashboard'))
    return render_template('create_ticket.html')

if __name__ == '__main__':
    app.run(debug=True)
