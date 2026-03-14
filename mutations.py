from neo4j_db import get_session
from datetime import datetime


def create_adoption_request(pet_id, adopter_id):

    session = get_session()

    query = """
    MATCH (p:Pet {id:$pet_id})
    MATCH (a:Adopter {id:$adopter_id})

    CREATE (r:AdoptionRequest {
        id: timestamp(),
        request_date: datetime(),
        status:'submitted'
    })

    CREATE (a)-[:REQUESTED]->(r)
    CREATE (r)-[:FOR_PET]->(p)

    RETURN r
    """

    result = session.run(query, pet_id=pet_id, adopter_id=adopter_id)

    record = result.single()

    r = record["r"]

    return {
        "id": r["id"],
        "pet_id": pet_id,
        "adopter_id": adopter_id,
        "request_date": str(r["request_date"]),
        "status": r["status"]
    }