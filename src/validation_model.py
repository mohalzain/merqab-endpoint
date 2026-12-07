from pydantic import BaseModel


class Request_validation(BaseModel):
    password: str
    title: str
    description: str



class Response_validation(BaseModel):
    classification: str
    reason: str
