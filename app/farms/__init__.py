from flask import Blueprint

bp = Blueprint('farms', __name__)

from app.farms import routes
