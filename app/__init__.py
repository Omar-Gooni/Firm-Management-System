from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_login import LoginManager
from config import Config

db = SQLAlchemy()
migrate = Migrate()
login = LoginManager()
login.login_view = 'auth.login'
login.login_message = 'Fadlan soo gal si aad u gashid boggan.'

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    login.init_app(app)

    # Register Blueprints
    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    from app.dashboard import bp as dashboard_bp
    app.register_blueprint(dashboard_bp)

    from app.farms import bp as farms_bp
    app.register_blueprint(farms_bp, url_prefix='/farms')

    from app.activities import bp as activities_bp
    app.register_blueprint(activities_bp, url_prefix='/activities')

    from app.expenses import bp as expenses_bp
    app.register_blueprint(expenses_bp, url_prefix='/expenses')

    from app.sales import bp as sales_bp
    app.register_blueprint(sales_bp, url_prefix='/sales')

    from app.inventory import bp as inventory_bp
    app.register_blueprint(inventory_bp, url_prefix='/inventory')

    from app.planning import bp as planning_bp
    app.register_blueprint(planning_bp, url_prefix='/planning')

    from app.reports import bp as reports_bp
    app.register_blueprint(reports_bp, url_prefix='/reports')

    from app.crops import bp as crops_bp
    app.register_blueprint(crops_bp, url_prefix='/crops')

    # Somali Translations mapping
    trans_map = {
        'pending': 'Waa dhiman yahay',
        'in_progress': 'Gacanta ayaa lagu hayaa',
        'done': 'Way dhammaatay',
        'todo': 'La qaban doono',
        'low': 'Hoose',
        'medium': 'Dhexe',
        'high': 'Sare',
        'in': 'Soo galay',
        'out': 'Baxay',
        'adjust': 'Saxid',
        'adjustment': 'Hagaajin',
        'seeds': 'Abuur',
        'fertilizer': 'Bacriminta',
        'pesticide': 'Daawo',
        'tools': 'Qalab',
        'fuel': 'Shidaal',
        'other': 'Kale',
        'labor': 'Shaqaale',
        'rent': 'Kiira',
        'utilities': 'Adeegyada',
        'repairs': 'Dayactir',
        'daily': 'Maalinle',
        'hourly': 'Saacadle',
        'fixed': 'Shubeel',
        'cash': 'Kaash',
        'evc': 'EVC Plus',
        'bank': 'Bangiga',
        'credit': 'Amaah',
        'waiting': 'Sugaya',
        'admin': 'Maamule',
        'manager': 'Kormeeraya',
        'worker': 'Shaqaale',
        'plowing': 'Falid',
        'planting': 'Beerid',
        'irrigation': 'Waraabin',
        'spraying': 'Buufin',
        'weeding': 'Ka bixinta dooga',
        'harvesting': 'Goosasho',
        'maintenance': 'Dayactir',
        'scouting': 'Kormeer',
        'transport': 'Gaadiid',
        'ha': 'Hektar',
        'acre': 'Eker',
        'Jan': 'Jann', 'Feb': 'Feb', 'Mar': 'Maar', 'Apr': 'Abr',
        'May': 'Maay', 'Jun': 'Juun', 'Jul': 'Lul', 'Aug': 'Ago',
        'Sep': 'Seb', 'Oct': 'Okt', 'Nov': 'Nof', 'Dec': 'Dis',
        'January': 'Jannaayo', 'February': 'Febraayo', 'March': 'Maarso', 'April': 'Abriil',
        'June': 'Juun', 'July': 'Luulyo', 'August': 'Agoosto',
        'September': 'Sebtembar', 'October': 'Oktoobar', 'November': 'Nofembar', 'December': 'Diseembar'
    }

    @app.template_filter('translate')
    def translate_filter(s):
        if not s:
            return s
        # Handle string like 'in_progress' or 'seeds'
        s_clean = str(s).lower().strip()
        return trans_map.get(s_clean, s)

    return app

from app import models
