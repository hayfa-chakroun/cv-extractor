from pydantic import BaseModel

class CVResult(BaseModel):
    first_name: str | None = None
    last_name: str | None = None
    email: str | None = None
    phone: str | None = None
    degree: str | None = None
