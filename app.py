from flask import Flask, render_template, url_for, redirect, request
import uuid
from datetime import datetime as dt

app = Flask(__name__)

history = []

@app.route('/')
@app.route('/home')
def index():

    planner = []
    return render_template("index.html", planner=planner)

@app.route('/add_event', methods=['POST'])
def add_event():
    title = request.form.get('title')
    event_dt = request.form.get('datetime')
    location = request.form.get('location')

    if title and event_dt and location:
        event = {
            'id': uuid.uuid4().hex,
            'title': title.strip(),
            'datetime': event_dt,
            'location': location.strip(),
            'description': '',
            'created_at': dt.now().strftime('%Y-%m-%d %H:%M')
        }
        # Add event only to history
        history.append(event.copy())

    return redirect(url_for('index'))

@app.route('/update_description/<event_id>', methods=['POST'])
def update_description(event_id):
    desc = request.form.get('description', '')
    for event in history:
        if event['id'] == event_id:
            event['description'] = desc
            break
    return redirect(url_for('history_view'))

@app.route('/delete_description/<event_id>', methods=['POST'])
def delete_description(event_id):
    for event in history:
        if event['id'] == event_id:
            event['description'] = ''
            break
    return redirect(url_for('history_view'))

@app.route('/delete_recent/<int:index>', methods=['POST'])
def delete_recent_event(index):
    if 0 <= index < len(history):
        history.pop(index)
    return redirect(url_for('recent_view'))

# History page
@app.route('/history')
def history_view():
    # Show all history events (or limit if you want)
    events = history[::-1]  # newest first
    return render_template('history.html', history=events)

@app.route('/recent')
def recent_view():
    # Get only the last 10 events, newest first
    events = history[::-1][:10]
    return render_template('recent.html', history=events)

@app.route('/delete/<int:index>', methods=['POST'])
def delete_event(index):
    if 0 <= index < len(history):
        history.pop(index)
    return redirect(url_for('recent_view'))

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=1001)