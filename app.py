from flask import Flask
from config import Config
from extensions import db, jwt, migrate
from routes import auth_bp, todos_bp

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
jwt.init_app(app)
migrate.init_app(app, db)

app.register_blueprint(auth_bp)
app.register_blueprint(todos_bp)

if __name__ == "__main__":
    app.run(debug=True)
