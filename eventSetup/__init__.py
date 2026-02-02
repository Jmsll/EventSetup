from flask import Flask
from .views import registration, report,index
def create_app():
    app = Flask(__name__)
    app.register_blueprint(index.ind)
    app.register_blueprint(registration.reg)
    app.register_blueprint(report.rept)
    return app