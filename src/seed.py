from app import app
from models import db, Planet, People, User


def seed():
    with app.app_context():
        db.create_all()

        if Planet.query.first() is None:
            planets = [
                Planet(name="Tatooine", climate="arid", terrain="desert", population="200000", diameter="10465", gravity="1.0 standard"),
                Planet(name="Alderaan", climate="temperate", terrain="grasslands, mountains", population="2000000000", diameter="12500", gravity="1.0 standard"),
                Planet(name="Yavin IV", climate="temperate, tropical", terrain="jungle, rainforests", population="1000", diameter="10200", gravity="1.0 standard"),
                Planet(name="Hoth", climate="frozen", terrain="tundra, ice caves", population="unknown", diameter="7200", gravity="1.1 standard"),
                Planet(name="Dagobah", climate="murky", terrain="swamp, jungles", population="unknown", diameter="8900", gravity="0.9 standard"),
                Planet(name="Bespin", climate="temperate", terrain="gas giant", population="6000000", diameter="118000", gravity="1.5 standard"),
                Planet(name="Endor", climate="temperate", terrain="forests, mountains", population="30000000", diameter="4900", gravity="0.85 standard"),
                Planet(name="Naboo", climate="temperate", terrain="grassy hills, swamps", population="4500000000", diameter="12120", gravity="1.0 standard"),
                Planet(name="Coruscant", climate="temperate", terrain="cityscape", population="1000000000000", diameter="12240", gravity="1.0 standard"),
                Planet(name="Kamino", climate="temperate", terrain="ocean", population="1000000000", diameter="19720", gravity="1.0 standard"),
            ]
            db.session.add_all(planets)
            db.session.commit()
            print("Planets seeded.")

        if People.query.first() is None:
            people = [
                People(name="Luke Skywalker", height="172", mass="77", hair_color="blond", skin_color="fair", eye_color="blue", gender="male"),
                People(name="C-3PO", height="167", mass="75", hair_color="n/a", skin_color="gold", eye_color="yellow", gender="n/a"),
                People(name="R2-D2", height="96", mass="32", hair_color="n/a", skin_color="white, blue", eye_color="red", gender="n/a"),
                People(name="Darth Vader", height="202", mass="136", hair_color="none", skin_color="white", eye_color="yellow", gender="male"),
                People(name="Leia Organa", height="150", mass="49", hair_color="brown", skin_color="light", eye_color="brown", gender="female"),
                People(name="Obi-Wan Kenobi", height="182", mass="77", hair_color="auburn, white", skin_color="fair", eye_color="blue-gray", gender="male"),
                People(name="Chewbacca", height="228", mass="112", hair_color="brown", skin_color="unknown", eye_color="blue", gender="male"),
                People(name="Han Solo", height="180", mass="80", hair_color="brown", skin_color="fair", eye_color="brown", gender="male"),
                People(name="Yoda", height="66", mass="17", hair_color="white", skin_color="green", eye_color="brown", gender="male"),
                People(name="Palpatine", height="170", mass="75", hair_color="grey", skin_color="pale", eye_color="yellow", gender="male"),
            ]
            db.session.add_all(people)
            db.session.commit()
            print("People seeded.")

        if User.query.first() is None:
            users = [
                User(email="luke@starwars.com", password="1234", is_active=True),
                User(email="leia@starwars.com", password="1234", is_active=True),
            ]
            db.session.add_all(users)
            db.session.commit()
            print("Users seeded.")


if __name__ == "__main__":
    seed()
    print("Database seeded successfully!")
