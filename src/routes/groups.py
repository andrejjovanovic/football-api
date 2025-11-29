from flask import Blueprint, request, jsonify, current_app
from ..extensions import db
from ..models import CompetitionTeam

groups_bp = Blueprint('groups', __name__)

@groups_bp.route('/phases/<int:phase_id>/groups', methods=['POST'])
def create_group(phase_id):
    from ..models import Group, Phase
    data = request.get_json()
    phase_id = request.view_args['phase_id']

    # Basic validation
    required = ['name']
    if not all(k in data for k in required):
        return jsonify({'error': 'Missing required fields'}), 400

    # Verify phase exists
    if not Phase.query.get(phase_id):
        return jsonify({'error': 'Invalid phase ID'}), 404

    group = Group(
        phase_id=phase_id,
        name=data['name'],
    )
    db.session.add(group)
    db.session.commit()

    return jsonify({
        'id': group.id,
        'phase_id': group.phase_id,
        'name': group.name,
    }), 201

@groups_bp.route('/phases/<int:phase_id>/teams', methods=['POST'])
def add_team_to_group(phase_id):
    from ..models import Group, Phase, Team, GroupTeam
    data = request.get_json()
    phase_id = request.view_args['phase_id']

    # Basic validation
    required = ['group_id', 'competition_team_id']
    if not all(k in data for k in required):
        return jsonify({'error': 'Missing required fields'}), 400

    # Verify phase exists
    if not Phase.query.get(phase_id):
        return jsonify({'error': 'Invalid phase ID'}), 404

    # Verify group exists and belongs to the phase
    group = Group.query.filter_by(id=data['group_id'], phase_id=phase_id).first()
    if not group:
        return jsonify({'error': 'Invalid group ID for this phase'}), 404

    # Verify team exists
    if not CompetitionTeam.query.get(data['competition_team_id']):
        return jsonify({'error': 'Invalid team ID'}), 404

    group_team = GroupTeam(
        group_id=data['group_id'],
        competition_team_id=data['competition_team_id'],
    )
    db.session.add(group_team)
    db.session.commit()

    return jsonify({
        'group_id': group_team.group_id,
        'competition_team_id': group_team.competition_team_id,
    }), 201