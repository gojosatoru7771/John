from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, EmailStr, ConfigDict
from .models import RoleChoices, ProjectStatusChoices, ServiceTypeChoices, ContactStatusChoices


class CountryBase(BaseModel):
    country_name: str
    country_code: Optional[str] = None

class CountryCreate(CountryBase):
    pass

class CountryResponse(CountryBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class ServiceCategoryBase(BaseModel):
    name: str
    icon: Optional[str] = None

class ServiceCategoryCreate(ServiceCategoryBase):
    pass

class ServiceCategoryResponse(ServiceCategoryBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class ServiceBase(BaseModel):
    title: str
    description: str
    icon: Optional[str] = None
    price: Optional[int] = None
    is_featured: bool = False
    category_id: int

class ServiceCreate(ServiceBase):
    pass

class ServiceResponse(ServiceBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class TeamMemberBase(BaseModel):
    first_name: str
    last_name: str
    position: str
    bio: Optional[str] = None
    photo: Optional[str] = None
    email: Optional[str] = None
    linkedin_url: Optional[str] = None
    country_id: Optional[int] = None
    is_active: bool = True

class TeamMemberCreate(TeamMemberBase):
    pass

class TeamMemberResponse(TeamMemberBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class ClientBase(BaseModel):
    company_name: str
    logo: Optional[str] = None
    website: Optional[str] = None
    description: Optional[str] = None
    country_id: Optional[int] = None
    is_featured: bool = False

class ClientCreate(ClientBase):
    pass

class ClientResponse(ClientBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class ProjectImageBase(BaseModel):
    image_url: str
    caption: Optional[str] = None
    project_id: int

class ProjectImageCreate(ProjectImageBase):
    pass

class ProjectImageResponse(ProjectImageBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


class ProjectBase(BaseModel):
    title: str
    description: str
    cover_image: Optional[str] = None
    project_url: Optional[str] = None
    service_id: int
    client_id: Optional[int] = None
    status: ProjectStatusChoices = ProjectStatusChoices.in_progress
    is_featured: bool = False
    completed_date: Optional[datetime] = None

class ProjectCreate(ProjectBase):
    pass

class ProjectResponse(ProjectBase):
    id: int
    created_date: datetime
    model_config = ConfigDict(from_attributes=True)


class ReviewBase(BaseModel):
    client_id: int
    author_name: str
    author_position: Optional[str] = None
    author_photo: Optional[str] = None
    rating: int
    text: str
    is_published: bool = False

class ReviewCreate(ReviewBase):
    pass

class ReviewResponse(ReviewBase):
    id: int
    created_date: datetime
    model_config = ConfigDict(from_attributes=True)


class ContactRequestBase(BaseModel):
    name: str
    email: EmailStr
    phone: Optional[str] = None
    subject: str
    message: str
    user_id: Optional[int] = None

class ContactRequestCreate(ContactRequestBase):
    pass

class ContactRequestResponse(ContactRequestBase):
    id: int
    status: ContactStatusChoices
    created_date: datetime
    model_config = ConfigDict(from_attributes=True)


class BlogPostBase(BaseModel):
    title: str
    slug: str
    preview_text: str
    content: str
    cover_image: Optional[str] = None
    is_published: bool = False

class BlogPostCreate(BlogPostBase):
    pass

class BlogPostResponse(BlogPostBase):
    id: int
    created_date: datetime
    updated_date: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)


class UserProfileBase(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    phone_number: Optional[str] = None
    user_image: Optional[str] = None
    user_role: RoleChoices = RoleChoices.client

class UserRegister(UserProfileBase):
    password: str

class UserResponse(UserProfileBase):
    id: int
    registered_date: datetime
    model_config = ConfigDict(from_attributes=True)


class UserLoginSchema(BaseModel):
    username: str
    password: str

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"

class RefreshTokenRequest(BaseModel):
    refresh_token: str
