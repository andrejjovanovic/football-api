from flask import Flask
from ..extensions import db
from .. import create_app
from ..models import Team, Continent, TeamContinent
import pycountry
from pycountry_convert import country_alpha2_to_continent_code
from datetime import datetime

def seed_countries():
    app = create_app()
    
    with app.app_context():
        print("Starting seed process...")
        
        # Map continent codes to names
        continent_map = {
            'NA': 'North America',
            'SA': 'South America',
            'AS': 'Asia',
            'EU': 'Europe',
            'AF': 'Africa',
            'OC': 'Oceania',
            'AN': 'Antarctica'
        }

        # Seed Continents
        print("Seeding Continents...")
        for code, name in continent_map.items():
            if not Continent.query.filter_by(name=name).first():
                db.session.add(Continent(name=name))
        db.session.commit() # Commit continents first

        # Seed Countries
        print("Seeding Countries...")
        for country in pycountry.countries:
            try:
                # Get continent code
                # pycountry_convert expects alpha2
                country_alpha2 = country.alpha_2
                
                try:
                    continent_code = country_alpha2_to_continent_code(country_alpha2)
                except KeyError:
                    # Fallback for some countries or skip
                    print(f"Could not find continent for {country.name} ({country_alpha2})")
                    continue

                continent_name = continent_map.get(continent_code)
                if not continent_name:
                    continue

                # Get Continent ID
                continent = Continent.query.filter_by(name=continent_name).first()
                
                # Check if team exists
                team = Team.query.filter_by(name=country.name).first()
                if not team:
                    team = Team(name=country.name)
                    db.session.add(team)
                    db.session.flush() # Get ID
                    
                    # Create Link
                    link = TeamContinent(
                        team_id=team.id, 
                        continent_id=continent.id, 
                        start_year=datetime.now().year
                    )
                    db.session.add(link)
                    print(f"Added {country.name} to {continent_name}")
                
            except Exception as e:
                print(f"Error processing {country.name}: {e}")

        db.session.commit()
        print("Seeding completed!")

if __name__ == '__main__':
    seed_countries()