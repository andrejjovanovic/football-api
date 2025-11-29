from flask import Blueprint, request, jsonify, current_app
from ..extensions import db

phases_bp = Blueprint('phases', __name__)

@phases_bp.route('/competitions/<int:comp_id>/phases', methods=['POST'])
def create_competition_phase(comp_id):
    from ..models import Phase, Competition
    data = request.get_json()
    comp_id = request.view_args['comp_id']

    # Basic validation
    required = ['name', 'type', 'rules', 'order']
    if not all(k in data for k in required):
        return jsonify({'error': 'Missing required fields'}), 400

    # Verify competition exists
    if not Competition.query.get(comp_id):
        return jsonify({'error': 'Invalid competition ID'}), 404

    phase = Phase(
        competition_id=comp_id,
        name=data['name'],
        type=data['type'],
        rules=data['rules'],
        order=data['order']
    )
    db.session.add(phase)
    db.session.commit()

    return jsonify({
        'id': phase.id,
        'competition_id': phase.competition_id,
        'name': phase.name,
        'rules': phase.rules,
        'type': phase.type,
        'order': phase.order
    }), 201

@phases_bp.route('/competitions/<int:comp_id>/phases', methods=['GET'])
def get_competition_phases(comp_id):
    from ..models import Phase, Competition
    comp_id = request.view_args['comp_id']

    # Verify competition exists
    if not Competition.query.get(comp_id):
        return jsonify({'error': 'Invalid competition ID'}), 404

    phases = Phase.query.filter_by(competition_id=comp_id).order_by(Phase.order).all()
    result = [{
        'id': p.id,
        'competition_id': p.competition_id,
        'name': p.name,
        'rules': p.rules,
        'type': p.type,
        'order': p.order
    } for p in phases]

    return jsonify(result), 200