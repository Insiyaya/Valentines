from flask import Flask, request, jsonify, render_template, redirect, url_for
from flask_sqlalchemy import SQLAlchemy 


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///movies.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)


class Movie(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    genre = db.Column(db.String(50), nullable=False)
    tickets_available = db.Column(db.Integer, nullable=False)

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(100), nullable=False)
    movie_id = db.Column(db.Integer, db.ForeignKey('movie.id'), nullable=False)

with app.app_context():
    db.create_all()


@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if request.method == 'POST':
        username = request.form['username']
        role = request.form['role']
        password = request.form['password'] 

        if role.lower() == 'admin':
            return redirect(url_for('admin_dashboard', username=username))
        elif role.lower() == 'user':
            return redirect(url_for('user_dashboard', username=username))
        else:
            return "Invalid role! Please enter 'admin' or 'user'."

    return render_template('login.html')


@app.route('/admin/dashboard')
def admin_dashboard():
    return "Welcome to the Admin Dashboard! You can manage movies here."


@app.route('/user/dashboard')
def user_dashboard():
    return "Welcome to the User Dashboard! You can browse and book movies here."

# Admin Endpoints
@app.route('/admin/movies', methods=['GET'])
def view_all_movies():
    movies = Movie.query.all()
    return jsonify([{"id": movie.id, "title": movie.title, "genre": movie.genre, "tickets_available": movie.tickets_available} for movie in movies])

@app.route('/admin/movies', methods=['POST'])
def add_movie():
    data = request.json
    new_movie = Movie(title=data['title'], genre=data['genre'], tickets_available=data['tickets_available'])
    db.session.add(new_movie)
    db.session.commit()
    return jsonify({"message": "Movie added successfully!"}), 201

@app.route('/admin/movies/<int:movie_id>', methods=['PUT'])
def update_movie(movie_id):
    data = request.json
    movie = Movie.query.get(movie_id)
    if not movie:
        return jsonify({"error": "Movie not found!"}), 404
    movie.title = data.get('title', movie.title)
    movie.genre = data.get('genre', movie.genre)
    movie.tickets_available = data.get('tickets_available', movie.tickets_available)
    db.session.commit()
    return jsonify({"message": "Movie updated successfully!"})

@app.route('/admin/movies/<int:movie_id>', methods=['DELETE'])
def delete_movie(movie_id):
    movie = Movie.query.get(movie_id)
    if not movie:
        return jsonify({"error": "Movie not found!"}), 404
    db.session.delete(movie)
    db.session.commit()
    return jsonify({"message": "Movie deleted successfully!"})

# User Endpoints
@app.route('/movies', methods=['GET'])
def view_movies():
    movies = Movie.query.all()
    return jsonify([{"id": movie.id, "title": movie.title, "genre": movie.genre, "tickets_available": movie.tickets_available} for movie in movies])

@app.route('/movies/<int:movie_id>/book', methods=['POST'])
def book_ticket(movie_id):
    data = request.json
    user_name = data.get('user_name')
    movie = Movie.query.get(movie_id)
    if not movie:
        return jsonify({"error": "Movie not found!"}), 404
    if movie.tickets_available <= 0:
        return jsonify({"error": "No tickets available!"}), 400
    movie.tickets_available -= 1
    booking = Booking(user_name=user_name, movie_id=movie_id)
    db.session.add(booking)
    db.session.commit()
    return jsonify({"message": f"Ticket booked successfully for {user_name}!"})

@app.route('/movies/<int:movie_id>/cancel', methods=['DELETE'])
def cancel_ticket(movie_id):
    data = request.json
    user_name = data.get('user_name')
    booking = Booking.query.filter_by(user_name=user_name, movie_id=movie_id).first()
    if not booking:
        return jsonify({"error": "Booking not found!"}), 404
    movie = Movie.query.get(movie_id)
    movie.tickets_available += 1
    db.session.delete(booking)
    db.session.commit()
    return jsonify({"message": f"Ticket canceled for {user_name}!"})

if __name__ == '__main__':
    app.run(debug=True)

#Dis is the code When v r implementing the frntnd 

# app = Flask(__name__)
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///movies.db'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# db = SQLAlchemy(app)

# class Movie(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     title = db.Column(db.String(100), nullable=False)
#     genre = db.Column(db.String(50), nullable=False)
#     tickets_available = db.Column(db.Integer, nullable=False)

# class Booking(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     user_name = db.Column(db.String(100), nullable=False)
#     movie_id = db.Column(db.Integer, db.ForeignKey('movie.id'), nullable=False)

# with app.app_context():
#     db.create_all()

# @app.route('/dashboard', methods=['GET', 'POST'])
# def dashboard():
#     if request.method == 'POST':
#         username = request.form['username']
#         role = request.form['role']
#         password = request.form['password'] 
        
#         # Role-based redirection
#         if role.lower() == 'admin':
#             return redirect(url_for('admin_dashboard', username=username))
#         elif role.lower() == 'user':
#             return redirect(url_for('user_dashboard', username=username))
#         else:
#             return "Invalid role! Please enter 'admin' or 'user'."
    
#     return render_template('login.html')

# @app.route('/admin/dashboard')
# def admin_dashboard():
#     return render_template('admin_dashboard.html')

# @app.route('/user/dashboard')
# def user_dashboard():
#     return render_template('user_dashboard.html')

# # Admin Endpoints
# @app.route('/admin/movies', methods=['GET'])
# def view_all_movies_admin():
#     movies = Movie.query.all()
#     return render_template('admin_movies.html', movies=movies)

# @app.route('/admin/movies', methods=['POST'])
# def add_movie():
#     title = request.form['title']
#     genre = request.form['genre']
#     tickets_available = request.form['tickets_available']
#     new_movie = Movie(title=title, genre=genre, tickets_available=tickets_available)
#     db.session.add(new_movie)
#     db.session.commit()
#     return redirect(url_for('view_all_movies_admin'))

# @app.route('/admin/movies/<int:movie_id>/edit', methods=['GET', 'POST'])
# def update_movie(movie_id):
#     movie = Movie.query.get(movie_id)
#     if request.method == 'POST':
#         movie.title = request.form['title']
#         movie.genre = request.form['genre']
#         movie.tickets_available = request.form['tickets_available']
#         db.session.commit()
#         return redirect(url_for('view_all_movies_admin'))
#     return render_template('edit_movie.html', movie=movie)


# @app.route('/admin/movies/<int:movie_id>/delete', methods=['GET', 'POST'])
# def delete_movie(movie_id):
#     movie = Movie.query.get(movie_id)
#     if movie:
#         db.session.delete(movie)
#         db.session.commit()
#     return redirect(url_for('view_all_movies_admin'))

# # User Endpoints
# @app.route('/movies', methods=['GET'])
# def view_movies_user():
#     movies = Movie.query.all()
#     return render_template('user_movies.html', movies=movies)

# @app.route('/movies/<int:movie_id>/book', methods=['POST'])
# def book_ticket(movie_id):
#     movie = Movie.query.get(movie_id)
#     user_name = request.form['user_name']
#     if movie and movie.tickets_available > 0:
#         booking = Booking(user_name=user_name, movie_id=movie_id)
#         movie.tickets_available -= 1
#         db.session.add(booking)
#         db.session.commit()
#         return redirect(url_for('view_movies_user'))
#     return "No tickets available or movie not found!"

# @app.route('/movies/<int:movie_id>/cancel', methods=['POST'])
# def cancel_ticket(movie_id):
#     movie = Movie.query.get(movie_id)
#     user_name = request.form['user_name']
#     booking = Booking.query.filter_by(user_name=user_name, movie_id=movie_id).first()
#     if booking:
#         movie.tickets_available += 1
#         db.session.delete(booking)
#         db.session.commit()
#         return redirect(url_for('view_movies_user'))
#     return "Booking not found!"

# if __name__ == '__main__':
#     app.run(debug=True)

