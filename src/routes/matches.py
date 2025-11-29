from flask import Blueprint, request, jsonify, current_app
from ..extensions import db

matches_bp = Blueprint('matches', __name__)

@matches_bp.route('/phases/<int:phase_id>/match', methods=['POST'])
def create_match(phase_id):
    from ..models import Match, Phase
    data = request.get_json()
    phase_id = request.view_args['phase_id']

    # Basic validation
    required = ['home_team_id', 'away_team_id', 'date']
    if not all(k in data for k in required):
        return jsonify({'error': 'Missing required fields'}), 400

    # Verify phase exists
    if not Phase.query.get(phase_id):
        return jsonify({'error': 'Invalid phase ID'}), 404

    match = Match(
        competition_id=Phase.query.get(phase_id).competition_id,
        phase_id=phase_id,
        home_team_id=data['home_team_id'],
        away_team_id=data['away_team_id'],
        group_id=data.get('group_id'),
        date=data['date'],
        status=data['status']
    )
    db.session.add(match)
    db.session.commit()

    return jsonify({
        'id': match.id,
        'phase_id': match.phase_id,
        'home_team_id': match.home_team_id,
        'away_team_id': match.away_team_id,
        'date': match.date,
        'status': match.status
    }), 201

@matches_bp.route('/phases/<int:phase_id>/matches', methods=['GET'])
def get_matches(phase_id):
    from ..models import Match, Phase
    phase_id = request.view_args['phase_id']

    # Verify phase exists
    if not Phase.query.get(phase_id):
        return jsonify({'error': 'Invalid phase ID'}), 404

    matches = Match.query.filter_by(phase_id=phase_id).all()
    result = [{
        'id': m.id,
        'phase_id': m.phase_id,
        'home_team_id': m.home_team_id,
        'away_team_id': m.away_team_id,
        'date': m.date,
        'status': m.status
    } for m in matches]

    return jsonify(result), 200

@matches_bp.route('/match/<int:match_id>', methods=['PUT'])
def update_match(match_id):
    from ..models import Match
    data = request.get_json()
    match = Match.query.get(match_id)

    if not match:
        return jsonify({'error': 'Match not found'}), 404

    # Update fields if provided
    for field in ['home_team_id', 'away_team_id', 'date', 'status', 'group_id']:
        if field in data:
            setattr(match, field, data[field])

    db.session.commit()

    return jsonify({
        'id': match.id,
        'phase_id': match.phase_id,
        'home_team_id': match.home_team_id,
        'away_team_id': match.away_team_id,
        'date': match.date,
        'status': match.status
    }), 200

@matches_bp.route('/match/<int:match_id>', methods=['PUT'])
def update_match_details(match_id):
    from ..models import Match
    data = request.get_json()
    match = Match.query.get(match_id)

    if not match:
        return jsonify({'error': 'Match not found'}), 404

    # Update fields if provided
    for field in ['home_team_id', 'away_team_id', 'date', 'status', 'group_id']:
        if field in data:
            setattr(match, field, data[field])

    db.session.commit()

    return jsonify({
        'id': match.id,
        'phase_id': match.phase_id,
        'home_team_id': match.home_team_id,
        'away_team_id': match.away_team_id,
        'date': match.date,
        'status': match.status
    }), 200

@matches_bp.route('/match/<int:match_id>/goals', methods=['POST'])
def add_goal_to_match(match_id):
    from ..models import Match, GoalScorer
    data = request.get_json()
    match = Match.query.get(match_id)
    print(match)

    if not match:
        return jsonify({'error': 'Match not found'}), 404

    # Basic validation
    required = ['team_id', 'player_id', 'minute']
    if not all(k in data for k in required):
        return jsonify({'error': 'Missing required fields'}), 400

    goal = GoalScorer(
        match_id=match_id,
        team_id=data['team_id'],
        player_id=data['player_id'],
        minute=data['minute'],
        type=data.get('type', 'regular')
    )
    db.session.add(goal)
    db.session.commit()

    return jsonify({
        'id': goal.id,
        'match_id': goal.match_id,
        'team_id': goal.team_id,
        'player_id': goal.player_id,
        'minute': goal.minute,
        'type': goal.type
    }), 201