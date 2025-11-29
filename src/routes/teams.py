from flask import Blueprint, request, jsonify, current_app
from datetime import datetime
from ..extensions import db
from ..models import Team, Continent, TeamContinent

teams_bp = Blueprint('teams', __name__)

# TODO: Check if team exists before creating || Handle team creation with migrations
@teams_bp.route('/teams', methods=['POST'])
def create_team():
    data = request.get_json()
    continent_name = data.get('continent')
    continent = Continent.query.filter_by(name=continent_name).first()
    if not data or 'name' not in data:
        return jsonify({'error': 'Name is required'}), 400
    if not continent_name:
        return jsonify({'error': 'Continent required'}), 400
    # Get or create continent
    if not continent:
        continent = Continent(name=continent_name)
        db.session.add(continent)
    team = Team(name=data['name'], logo_url=data.get('logo_url'))
    db.session.add(team)
    db.session.flush()
    team_continent = TeamContinent(team_id=team.id, continent_id=continent.id, start_year=datetime.now().year)
    db.session.add(team_continent)
    db.session.commit()
    return jsonify({'id': team.id, 'name': team.name}), 201

@teams_bp.route('/teams', methods=['GET'])
def get_teams():
    from ..models import Team, Continent, TeamContinent
    teams = db.session.query(Team, Continent.name.label('continent')). \
        join(TeamContinent, Team.id == TeamContinent.team_id). \
        join(Continent, TeamContinent.continent_id == Continent.id). \
        filter(TeamContinent.end_year.is_(None)).all()
    result = [{'id': team.id, 'name': team.name, "logo_url": team.logo_url, "continent": continent} for team, continent in teams]
    return jsonify(result), 200