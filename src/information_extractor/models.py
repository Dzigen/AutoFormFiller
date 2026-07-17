from typing import List, Optional
from pydantic import BaseModel, Field, field_validator
import re


class ClientData(BaseModel):
    first_name: Optional[str] = Field(None, description="Имя клиента. Если нет, верни None")
    last_name: Optional[str] = Field(None, description="Фамилия клиента. Если нет, верни None")
    patronymic: Optional[str] = Field(None, description="Отчество клиента. Если нет, верни None")


class ContactData(BaseModel):
    phone: Optional[str] = Field(None, description="Номер телефона. Если нет, верни None")
    email: Optional[str] = Field(None, description="Email адрес. Если нет, верни None")

    @field_validator('phone', mode='before')
    @classmethod
    def normalize_phone(cls, v):
        if v is None or v == "Не указано" or not str(v).strip():
            return None
        clean = re.sub(r'[\s\-\(\)\+]', '', str(v))
        if clean.startswith("8"):
            clean = "+7" + clean[1:]
        elif clean.startswith("7"):
            clean = "+" + clean
        elif len(clean) == 10:
            clean = "+7" + clean
        return clean


class TourData(BaseModel):
    tour_info: Optional[str] = Field(None, description="Название тура или описание. Если нет, верни None")
    date: Optional[str] = Field(None, description="Дата поездки. Если нет, верни None")

    @field_validator('date', mode='before')
    @classmethod
    def normalize_date(cls, v):
        if v is None or v == "Не указано" or not str(v).strip():
            return None
        date_str = str(v).strip()
        if re.match(r'\d{2}[./]\d{2}[./]\d{4}', date_str):
            return date_str.replace("/", ".")
        if re.match(r'\d{4}-\d{2}-\d{2}', date_str):
            parts = date_str.split("-")
            return f"{parts[2]}.{parts[1]}.{parts[0]}"
        return date_str


class TouristsData(BaseModel):
    tourists: Optional[List[str]] = Field(None, description="Список полных имён туристов. Если нет, верни None")


class TourPackageData(BaseModel):
    tour_package: Optional[List[str]] = Field(None, description="Список услуг турпакета. Если нет, верни None")


class CommentData(BaseModel):
    additional_comment: Optional[str] = Field(None, description="Дополнительные пожелания. Если нет, верни None")