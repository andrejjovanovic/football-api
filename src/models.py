from flask_sqlalchemy import SQLAlchemy
from .extensions import db

# Competition Types
class CompetitionType(db.Model):
    __tablename__ = 'competition_types'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)

# Competitions
class Competition(db.Model):
    __tablename__ = 'competitions'
    id = db.Column(db.Integer, primary_key=True)
    type_id = db.Column(db.Integer, db.ForeignKey('competition_types.id'), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    settings = db.Column(db.JSON, nullable=False)

# Teams
class Team(db.Model):
    __tablename__ = 'teams'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    logo_url = db.Column(db.String(500))

# Players
class Player(db.Model):
    __tablename__ = 'players'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), nullable=False)
    position = db.Column(db.String(20), nullable=False)

# Competition Teams (many-to-many)
class CompetitionTeam(db.Model):
    __tablename__ = 'competition_teams'
    id = db.Column(db.Integer, primary_key=True) # Add this
    competition_id = db.Column(db.Integer, db.ForeignKey('competitions.id'), nullable=False)
    team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), nullable=False)
    status = db.Column(db.String(20), nullable=False)
    __table_args__ = (db.UniqueConstraint('competition_id', 'team_id'),)

# Phases
class Phase(db.Model):
    __tablename__ = 'phases'
    id = db.Column(db.Integer, primary_key=True)
    competition_id = db.Column(db.Integer, db.ForeignKey('competitions.id'), nullable=False)
    name = db.Column(db.String(50), nullable=False)
    type = db.Column(db.String(20), nullable=False)  # 'group' or 'knockout'
    rules = db.Column(db.JSON, nullable=False)
    order = db.Column(db.Integer, nullable=False)

# Groups
class Group(db.Model):
    __tablename__ = 'groups'
    id = db.Column(db.Integer, primary_key=True)
    phase_id = db.Column(db.Integer, db.ForeignKey('phases.id'), nullable=False)
    name = db.Column(db.String(10), nullable=False)

# Group Teams
class GroupTeam(db.Model):
    __tablename__ = 'group_teams'
    group_id = db.Column(db.Integer, db.ForeignKey('groups.id'), primary_key=True)
    competition_team_id = db.Column(db.Integer, db.ForeignKey('competition_teams.id'), primary_key=True)

# Matches
class Match(db.Model):
    __tablename__ = 'matches'
    id = db.Column(db.Integer, primary_key=True)
    competition_id = db.Column(db.Integer, db.ForeignKey('competitions.id'), nullable=False)
    home_team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), nullable=False)
    away_team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), nullable=False)
    phase_id = db.Column(db.Integer, db.ForeignKey('phases.id'), nullable=False)
    group_id = db.Column(db.Integer, db.ForeignKey('groups.id'), nullable=True)
    date = db.Column(db.DateTime, nullable=False)
    home_score = db.Column(db.Integer, nullable=True)
    away_score = db.Column(db.Integer, nullable=True)
    status = db.Column(db.String(20), nullable=False)

# Continents
class Continent(db.Model):
    __tablename__ = 'continents'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)

# Team Continents (historical)
class TeamContinent(db.Model):
    __tablename__ = 'team_continents'
    id = db.Column(db.Integer, primary_key=True)
    team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), nullable=False)
    continent_id = db.Column(db.Integer, db.ForeignKey('continents.id'), nullable=False)
    start_year = db.Column(db.Integer, nullable=False)
    end_year = db.Column(db.Integer, nullable=True)  # NULL for current

# Goal Scorers
class GoalScorer(db.Model):
    __tablename__ = 'goal_scorers'
    id = db.Column(db.Integer, primary_key=True)
    match_id = db.Column(db.Integer, db.ForeignKey('matches.id'), nullable=False)
    player_id = db.Column(db.Integer, db.ForeignKey('players.id'), nullable=False)
    team_id = db.Column(db.Integer, db.ForeignKey('teams.id'), nullable=False)
    minute = db.Column(db.Integer, nullable=False)
    type = db.Column(db.String(20), nullable=False)  # 'goal' or 'own_goal'