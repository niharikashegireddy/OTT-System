from flask import Flask, render_template_string, request

app = Flask(__name__)

movies = {
    "family": ["Home Alone", "The Lion King", "Frozen", "Toy Story"],
    "drama": ["The Pursuit of Happyness", "Forrest Gump", "The Shawshank Redemption"],
    "action": ["Avengers", "John Wick", "Mad Max: Fury Road"],
    "love": ["Titanic", "The Notebook", "A Walk to Remember"],
}

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Movie Recommendation</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(to right, #74ebd5, #acb6e5);
            text-align: center;
            padding: 50px;
        }
        h2 {
            font-size: 40px;
            color: #2c3e50;
        }
        input {
            padding: 12px;
            width: 250px;
            font-size: 18px;
            border-radius: 8px;
            border: 2px solid #2c3e50;
        }
        button {
            padding: 12px 20px;
            font-size: 18px;
            border-radius: 8px;
            border: none;
            background: #2c3e50;
            color: white;
            cursor: pointer;
        }
        button:hover {
            background: #34495e;
        }
        h3 {
            font-size: 28px;
            color: #e74c3c;
        }
        ul {
            list-style-type: none;
            padding: 0;
        }
        li {
            font-size: 22px;
            background: white;
            margin: 8px auto;
            padding: 10px;
            width: 300px;
            border-radius: 8px;
            box-shadow: 0px 0px 10px rgba(0,0,0,0.1);
        }
        p {
            font-size: 22px;
            color: #555;
        }
    </style>
</head>
<body>

    <h2>🎬 Search Movies by Genre</h2>

    <form method="post">
        <input type="text" name="genre" placeholder="Enter genre..." required>
        <button type="submit">Search</button>
    </form>

    <h3>Results:</h3>

    {% if movies %}
        <ul>
            {% for movie in movies %}
                <li>{{ movie }}</li>
            {% endfor %}
        </ul>
    {% else %}
        <p>No movies found.</p>
    {% endif %}

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = []
    if request.method == "POST":
        genre = request.form.get("genre", "").lower().strip()

        for key in movies:
            if genre in key:
                result = movies[key]
                break

    return render_template_string(html, movies=result)

if __name__ == "__main__":
    app.run(debug=True)