import strawberry
from typing import List
from models import Pet, AdoptionRequest
import queries
import mutations


@strawberry.type
class Query:

    @strawberry.field
    def pets(self) -> List[Pet]:
        data = queries.get_all_pets()
        return [Pet(**p) for p in data]


@strawberry.type
class Mutation:

    @strawberry.mutation
    def createAdoptionRequest(self, pet_id: int, adopter_id: int) -> AdoptionRequest:
        data = mutations.create_adoption_request(pet_id, adopter_id)
        return AdoptionRequest(**data)


schema = strawberry.Schema(query=Query, mutation=Mutation)