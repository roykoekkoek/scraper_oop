from typing import Optional
from pydantic import BaseModel

class ABNVacancy(BaseModel):
    id: str
    salary_bottom: int
    salary_top: int
    description: str
    experience_years: int
    city: str

class Vacancy(BaseModel):
    id: int
    external_id: str
    company: str
    salary_bottom: Optional[int]
    salary_top: Optional[int]
    salary: int
    description: str
    experience_years: Optional[int]
    city: str

class VacancyCreate(BaseModel):
    external_id: str
    company: str
    salary_bottom: Optional[int]
    salary_top: Optional[int]
    salary: int
    description: str
    experience_years: Optional[int]
    city: str

