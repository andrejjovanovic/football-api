from flask import Blueprint, request, jsonify, current_app
from ..extensions import db

competitions_bp = Blueprint('competitions', __name__)

# --- Competition Types ---

@competitions_bp.route('/competitions/types', methods=['POST'])
def create_competition_type():
    from ..models import CompetitionType
    data = request.get_json()
    if not data or 'name' not in data:
        return jsonify({'error': 'Name is required'}), 400
    
    # Check if exists
    if CompetitionType.query.filter_by(name=data['name']).first():
        return jsonify({'error': 'Competition type already exists'}), 400

    comp_type = CompetitionType(name=data['name'])
    db.session.add(comp_type)
    db.session.commit()
    return jsonify({'id': comp_type.id, 'name': comp_type.name}), 201

@competitions_bp.route('/competitions/types', methods=['GET'])
def get_competition_types():
    from ..models import CompetitionType
    types = CompetitionType.query.all()
    return jsonify([{'id': t.id, 'name': t.name} for t in types]), 200

# --- Competitions ---

@competitions_bp.route('/competitions', methods=['POST'])
def create_competition():
    from ..models import Competition, CompetitionType
    data = request.get_json()
    
    # Basic validation
    required = ['type_id', 'year', 'settings']
    if not all(k in data for k in required):
        return jsonify({'error': 'Missing required fields'}), 400

    # Verify type exists
    if not CompetitionType.query.get(data['type_id']):
        return jsonify({'error': 'Invalid type_id'}), 404

    comp = Competition(
        type_id=data['type_id'],
        year=data['year'],
        settings=data['settings']
    )
    db.session.add(comp)
    db.session.commit()
    
    return jsonify({
        'id': comp.id,
        'type_id': comp.type_id,
        'year': comp.year,
        'settings': comp.settings
    }), 201

@competitions_bp.route('/competitions', methods=['GET'])
def get_competitions():
    from ..models import Competition, CompetitionType
    # Join to include type name for convenience
    comps = db.session.query(Competition, CompetitionType).join(CompetitionType).all()
    
    result = []
    for comp, comp_type in comps:
        result.append({
            'id': comp.id,
            'year': comp.year,
            'type': comp_type.name,
            'type_id': comp.type_id,
            'settings': comp.settings
        })
    return jsonify(result), 200

@competitions_bp.route('/competitions/<int:comp_id>/teams', methods=['POST'])
def add_teams_to_competition(comp_id):
    from ..models import Competition, CompetitionTeam, Team
    data = request.get_json()
    if not data or 'team_ids' not in data:
        return jsonify({'error': 'team_ids list is required'}), 400
    competition = Competition.query.get(comp_id)
    if not competition:
        return jsonify({'error': 'Competition not found'}), 404
    added_teams = []
    for team_id in data['team_ids']:
        team = Team.query.get(team_id)
        if not team:
            continue
        # Check if already added
        if CompetitionTeam.query.filter_by(competition_id=comp_id, team_id=team_id).first():
            continue
        comp_team = CompetitionTeam(
            competition_id=comp_id,
            team_id=team_id,
            status='active'
        )
        db.session.add(comp_team)
        added_teams.append(team_id)
    db.session.commit()
    return jsonify({'added_team_ids': added_teams}), 201

@competitions_bp.route('/competitions/<int:comp_id>/teams', methods=['GET'])
def get_competition_teams(comp_id):
    from ..models import CompetitionTeam, Team
    comp_teams = db.session.query(CompetitionTeam, Team). \
        join(Team, CompetitionTeam.team_id == Team.id). \
        filter(CompetitionTeam.competition_id == comp_id).all()

    result = []
    for comp_team, team in comp_teams:
        result.append({
            'team_id': team.id,
            'team_name': team.name,
            'status': comp_team.status
        })
    return jsonify(result), 200