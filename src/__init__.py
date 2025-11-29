from flask import Flask
from .extensions import db, migrate

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:example@db/myapp'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)

    # Import and register blueprints after db is initialized
    from .routes.teams import teams_bp
    from .routes.competitions import competitions_bp
    from .routes.phases import phases_bp
    from .routes.groups import groups_bp
    from .routes.matches import matches_bp
    app.register_blueprint(teams_bp, url_prefix='/api')
    app.register_blueprint(competitions_bp, url_prefix='/api')
    app.register_blueprint(phases_bp, url_prefix='/api')
    app.register_blueprint(groups_bp, url_prefix='/api')
    app.register_blueprint(matches_bp, url_prefix='/api')

    return app