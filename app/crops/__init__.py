from flask import Blueprint

bp = Blueprint('crops', __name__)

from app.crops import routes
