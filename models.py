import strawberry
from enum import Enum
from typing import Optional


@strawberry.enum
class RequestStatus(Enum):
    submitted = "submitted"
    approved = "approved"
    rejected = "rejected"


@strawberry.type
class Shelter:
    id: int
    name: str
    location: str
    contact_info: str


@strawberry.type
class Pet:
    id: int
    shelter_id: int
    name: str
    species: str
    breed: str
    age: int
    status: str


@strawberry.type
class Adopter:
    id: int
    name: str
    email: str
    phone: str


@strawberry.type
class AdoptionRequest:
    id: int
    pet_id: int
    adopter_id: int
    request_date: str
    status: RequestStatus


@strawberry.type
class Review:
    id: int
    shelter_id: int
    adopter_id: int
    rating: int
    comment: Optional[str]