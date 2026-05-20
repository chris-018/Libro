"""
LibraryPro Management Module
"""
import sqlite3
from datetime import date
from typing import List, Dict, Tuple, Any

def get_connection():
    conn = sqlite3.connect('library.db')
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn

def initialize_db():
    conn = get_connection()
    conn.execute('''CREATE TABLE IF NOT EXISTS books (
        book_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        genre TEXT,
        quantity INTEGER NOT NULL DEFAULT 1,
        created_at TEXT DEFAULT (date('now'))
    )''')
    conn.execute('''CREATE TABLE IF NOT EXISTS members (
        member_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        created_at TEXT DEFAULT (date('now'))
    )''')
    conn.execute('''CREATE TABLE IF NOT EXISTS borrowings (
        borrow_id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER NOT NULL,
        member_id INTEGER NOT NULL,
        borrow_date TEXT NOT NULL,
        return_date TEXT,
        status TEXT NOT NULL DEFAULT 'borrowed',
        FOREIGN KEY (book_id) REFERENCES books(book_id),
        FOREIGN KEY (member_id) REFERENCES members(member_id)
    )''')
    conn.commit()
    conn.close()

def fetch_all(query, params=()):
    conn = get_connection()
    try:
        rows = conn.execute(query, params).fetchall()
        return [dict(r) for r in rows]
    finally:
        conn.close()

def execute_query(query, params=()):
    conn = get_connection()
    try:
        conn.execute(query, params)
        conn.commit()
        return True, 'Success'
    except sqlite3.IntegrityError as e:
        return False, f'Database integrity error: {str(e)}'
    except Exception as e:
        return False, f'Error: {str(e)}'
    finally:
        conn.close()

def get_stats():
    conn = get_connection()
    try:
        total_books = conn.execute('SELECT COUNT(*) FROM books').fetchone()[0]
        total_members = conn.execute('SELECT COUNT(*) FROM members').fetchone()[0]
        borrowed = conn.execute('SELECT COUNT(*) FROM borrowings WHERE status=\"borrowed\"').fetchone()[0]
        returned = conn.execute('SELECT COUNT(*) FROM borrowings WHERE status=\"returned\"').fetchone()[0]
        return total_books, total_members, borrowed, returned
    finally:
        conn.close()

def get_all_books():
    return fetch_all('SELECT * FROM books ORDER BY created_at DESC, book_id DESC')

def get_available_books():
    return fetch_all('SELECT * FROM books WHERE quantity > 0 ORDER BY title ASC')

def add_book(title, author, genre='', quantity=1):
    if not title or not author:
        return False, 'Title and Author are required.'
    return execute_query('INSERT INTO books (title, author, genre, quantity) VALUES (?, ?, ?, ?)',
        (title.strip(), author.strip(), genre.strip(), max(1, quantity)))

def update_book(book_id, title, author, genre='', quantity=0):
    if not title or not author:
        return False, 'Title and Author are required.'
    return execute_query('UPDATE books SET title=?, author=?, genre=?, quantity=? WHERE book_id=?',
        (title.strip(), author.strip(), genre.strip(), max(0, quantity), book_id))

def delete_book(book_id):
    conn = get_connection()
    try:
        conn.execute('BEGIN TRANSACTION')
        conn.execute('DELETE FROM borrowings WHERE book_id=?', (book_id,))
        conn.execute('DELETE FROM books WHERE book_id=?', (book_id,))
        conn.commit()
        return True, 'Book deleted successfully.'
    except Exception as e:
        conn.rollback()
        return False, f'Error deleting book: {str(e)}'
    finally:
        conn.close()

def get_all_members():
    return fetch_all('SELECT * FROM members ORDER BY created_at DESC, member_id DESC')

def get_members_ordered():
    return fetch_all('SELECT * FROM members ORDER BY name ASC')

def add_member(name, email):
    if not name or not email:
        return False, 'Name and Email are required.'
    email = email.strip().lower()
    if '@' not in email:
        return False, 'Please provide a valid email address.'
    return execute_query('INSERT INTO members (name, email) VALUES (?, ?)', (name.strip(), email))

def update_member(member_id, name, email):
    if not name or not email:
        return False, 'Name and Email are required.'
    email = email.strip().lower()
    if '@' not in email:
        return False, 'Please provide a valid email address.'
    return execute_query('UPDATE members SET name=?, email=? WHERE member_id=?', (name.strip(), email, member_id))

def delete_member(member_id):
    conn = get_connection()
    try:
        conn.execute('BEGIN TRANSACTION')
        conn.execute('DELETE FROM borrowings WHERE member_id=?', (member_id,))
        conn.execute('DELETE FROM members WHERE member_id=?', (member_id,))
        conn.commit()
        return True, 'Member deleted successfully.'
    except Exception as e:
        conn.rollback()
        return False, f'Error deleting member: {str(e)}'
    finally:
        conn.close()

def get_all_borrowings():
    return fetch_all('''SELECT br.borrow_id, b.title AS book, m.name AS member, br.borrow_date, br.return_date, br.status
        FROM borrowings br
        JOIN books b ON br.book_id = b.book_id
        JOIN members m ON br.member_id = m.member_id
        ORDER BY br.borrow_id DESC''')

def get_active_borrowings():
    return fetch_all('''SELECT br.borrow_id, b.title, m.name FROM borrowings br
        JOIN books b ON br.book_id = b.book_id
        JOIN members m ON br.member_id = m.member_id
        WHERE br.status = 'borrowed'
        ORDER BY br.borrow_date ASC''')

def borrow_book(book_id, member_id):
    conn = get_connection()
    try:
        conn.execute('BEGIN TRANSACTION')
        book = conn.execute('SELECT quantity FROM books WHERE book_id=?', (book_id,)).fetchone()
        if not book:
            raise ValueError('Book not found.')
        if book['quantity'] <= 0:
            raise ValueError('This book is not available for borrowing.')
        existing = conn.execute('SELECT * FROM borrowings WHERE book_id=? AND member_id=? AND status=\"borrowed\"',
            (book_id, member_id)).fetchone()
        if existing:
            raise ValueError('This member is already borrowing this book.')
        conn.execute('UPDATE books SET quantity = quantity - 1 WHERE book_id=?', (book_id,))
        conn.execute('INSERT INTO borrowings (book_id, member_id, borrow_date, status) VALUES (?, ?, ?, \"borrowed\")',
            (book_id, member_id, str(date.today())))
        conn.commit()
        return True, 'Book borrowed successfully.'
    except ValueError as ve:
        conn.rollback()
        return False, str(ve)
    except Exception as e:
        conn.rollback()
        return False, f'Error borrowing book: {str(e)}'
    finally:
        conn.close()

def return_book(borrow_id):
    conn = get_connection()
    try:
        conn.execute('BEGIN TRANSACTION')
        record = conn.execute('SELECT * FROM borrowings WHERE borrow_id=? AND status=\"borrowed\"', (borrow_id,)).fetchone()
        if not record:
            raise ValueError('Active borrowing record not found.')
        conn.execute('UPDATE borrowings SET return_date=?, status=\"returned\" WHERE borrow_id=?',
            (str(date.today()), borrow_id))
        conn.execute('UPDATE books SET quantity = quantity + 1 WHERE book_id=?', (record['book_id'],))
        conn.commit()
        return True, 'Book returned successfully.'
    except ValueError as ve:
        conn.rollback()
        return False, str(ve)
    except Exception as e:
        conn.rollback()
        return False, f'Error returning book: {str(e)}'
    finally:
        conn.close()
