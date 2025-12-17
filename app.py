from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
db = SQLAlchemy(app)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    task_text = db.Column(db.String(200))
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()


@app.route('/', methods=['GET', 'POST'])
def homepage():
    tasks = Task.query.all()
    if request.method == 'POST':
        t = request.form['pupupu']
        my_task = Task(task_text=t)
        db.session.add(my_task)
        db.session.commit()
        return redirect('/')
    return render_template('homepage.html', tasks = tasks)


@app.route('/delete/<int:id>')
def delete(id):
    t = Task.query.get(id)
    db.session.delete(t)
    db.session.commit()
    return redirect('/')


@app.route('/about')
def about():
    return render_template('about.html')


if __name__ == '__main__':
    app.run(debug=True, port=5001, use_reloader=False)