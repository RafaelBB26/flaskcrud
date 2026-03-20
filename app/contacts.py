from flask import Blueprint, request, render_template, redirect, url_for, flash
from app.db import mysql

contacts = Blueprint('contacts', __name__, template_folder='templates')


@contacts.route('/')
def Index():
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM contacts')
    data = cur.fetchall()
    cur.close()
    return render_template('index.html', contacts=data)


@contacts.route('/add_contact', methods=['POST'])
def add_contact():
    fullname = request.form['fullname']
    phone = request.form['phone']
    email = request.form['email']

    try:
        cur = mysql.connection.cursor()
        cur.execute(
            "INSERT INTO contacts (fullname, phone, email) VALUES (%s,%s,%s)",
            (fullname, phone, email)
        )
        mysql.connection.commit()
        flash('Contact Added successfully')

    except Exception as e:
        print(e)
        flash(str(e))

    return redirect(url_for('contacts.Index'))


@contacts.route('/edit/<id>', methods=['GET'])
def get_contact(id):
    cur = mysql.connection.cursor()
    cur.execute('SELECT * FROM contacts WHERE id = %s', (id,))
    data = cur.fetchall()
    cur.close()
    return render_template('edit-contact.html', contact=data[0])


@contacts.route('/update/<id>', methods=['POST'])
def update_contact(id):
    fullname = request.form['fullname']
    phone = request.form['phone']
    email = request.form['email']

    cur = mysql.connection.cursor()
    cur.execute("""
        UPDATE contacts
        SET fullname = %s,
            email = %s,
            phone = %s
        WHERE id = %s
    """, (fullname, email, phone, id))

    mysql.connection.commit()
    flash('Contact Updated Successfully')

    return redirect(url_for('contacts.Index'))


@contacts.route('/delete/<string:id>', methods=['GET'])
def delete_contact(id):
    cur = mysql.connection.cursor()
    cur.execute('DELETE FROM contacts WHERE id = %s', (id,))
    mysql.connection.commit()
    flash('Contact Removed Successfully')

    return redirect(url_for('contacts.Index'))