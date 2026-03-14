from neo4j_db import get_session


def get_all_pets():

    session = get_session()

    query = """
    MATCH (p:Pet)
    RETURN p
    """

    result = session.run(query)

    pets = []

    for record in result:
        p = record["p"]

        pets.append({
            "id": p["id"],
            "shelter_id": p.get("shelter_id"),
            "name": p["name"],
            "species": p["species"],
            "breed": p["breed"],
            "age": p["age"],
            "status": p["status"]
        })

    return pets