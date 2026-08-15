from flask import Flask
from database import db
from routers.chamado_router import chamado_bp
from routers.usuario_router import usuario_bp

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///helpdesk.db" # mysql:///user:passw@host:port/database
app.config["SECRET_KEY"] = 'minhachavesupersecretaqueninguemvaidescobrir'

db.init_app(app)

app.register_blueprint(chamado_bp)
app.register_blueprint(usuario_bp)

with app.app_context():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)