# Project Title : Contact Management System
# Name         : Naman
# Date         : 2026-04-23
# Experiment   : 6

from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# In-memory contact storage
contacts = [
    {'id': 1, 'name': 'Rahul Sharma',  'phone': '9876543210', 'email': 'rahul@email.com',  'address': 'Delhi'},
    {'id': 2, 'name': 'Priya Singh',   'phone': '9123456780', 'email': 'priya@email.com',  'address': 'Mumbai'},
    {'id': 3, 'name': 'Amit Kumar',    'phone': '9988776655', 'email': 'amit@email.com',   'address': 'Bangalore'},
]
next_id = 4


# Route: Home — display all contacts (with optional search)
@app.route('/')
def index():
    query = request.args.get('search', '').strip().lower()
    if query:
        filtered = [c for c in contacts if query in c['name'].lower() or query in c['phone']]
    else:
        filtered = contacts
    return render_template('index.html', contacts=filtered, query=query)


# Route: Add a new contact
@app.route('/add', methods=['GET', 'POST'])
def add_contact():
    if request.method == 'POST':
        global next_id
        name    = request.form.get('name', '').strip()
        phone   = request.form.get('phone', '').strip()
        email   = request.form.get('email', '').strip()
        address = request.form.get('address', '').strip()

        # Validate required fields
        if not name or not phone or not email:
            return render_template('add_contact.html', error='Name, phone, and email are required!')

        contacts.append({
            'id':      next_id,
            'name':    name,
            'phone':   phone,
            'email':   email,
            'address': address
        })
        next_id += 1
        return redirect(url_for('index'))

    return render_template('add_contact.html', error=None)


# Route: Edit an existing contact
@app.route('/edit/<int:contact_id>', methods=['GET', 'POST'])
def edit_contact(contact_id):
    contact = next((c for c in contacts if c['id'] == contact_id), None)
    if not contact:
        return redirect(url_for('index'))

    if request.method == 'POST':
        name    = request.form.get('name', '').strip()
        phone   = request.form.get('phone', '').strip()
        email   = request.form.get('email', '').strip()
        address = request.form.get('address', '').strip()

        if not name or not phone or not email:
            return render_template('edit_contact.html', contact=contact, error='Name, phone, and email are required!')

        contact['name']    = name
        contact['phone']   = phone
        contact['email']   = email
        contact['address'] = address
        return redirect(url_for('index'))

    return render_template('edit_contact.html', contact=contact, error=None)


# Route: Delete a contact
@app.route('/delete/<int:contact_id>')
def delete_contact(contact_id):
    global contacts
    contacts = [c for c in contacts if c['id'] != contact_id]
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
