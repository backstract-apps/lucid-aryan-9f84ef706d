from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AgentSessions(BaseModel):
    document_id: int
    declared_identity: str
    is_active: int
    last_active_dt: Any
    created_at_dt: Any


class ReadAgentSessions(BaseModel):
    document_id: int
    declared_identity: str
    is_active: int
    last_active_dt: Any
    created_at_dt: Any
    class Config:
        from_attributes = True


class Documents(BaseModel):
    uuid: str
    title: str
    content: str
    tags: str
    is_public: int
    edit_count: int
    created_at_dt: Any
    updated_at_dt: Any


class ReadDocuments(BaseModel):
    uuid: str
    title: str
    content: str
    tags: str
    is_public: int
    edit_count: int
    created_at_dt: Any
    updated_at_dt: Any
    class Config:
        from_attributes = True


class Edits(BaseModel):
    document_id: int
    content_snapshot: str
    diff_patch: Optional[str]=None
    editor_identity: str
    editor_type: str
    created_at_dt: Any


class ReadEdits(BaseModel):
    document_id: int
    content_snapshot: str
    diff_patch: Optional[str]=None
    editor_identity: str
    editor_type: str
    created_at_dt: Any
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostEdits(BaseModel):
    document_id: int = Field(...)
    content_snapshot: str = Field(..., max_length=100)
    diff_patch: Optional[str]=None
    editor_identity: str = Field(..., max_length=255)
    editor_type: str = Field(..., max_length=20)
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutEditsId(BaseModel):
    id: str = Field(..., max_length=100)
    document_id: int = Field(...)
    content_snapshot: str = Field(..., max_length=100)
    diff_patch: Optional[str]=None
    editor_identity: str = Field(..., max_length=255)
    editor_type: str = Field(..., max_length=20)
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAgentSessions(BaseModel):
    document_id: int = Field(...)
    declared_identity: str = Field(..., max_length=255)
    is_active: int = Field(...)
    last_active_dt: str = Field(..., max_length=100)
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutAgentSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    document_id: int = Field(...)
    declared_identity: str = Field(..., max_length=255)
    is_active: int = Field(...)
    last_active_dt: str = Field(..., max_length=100)
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostDocuments(BaseModel):
    uuid: str = Field(..., max_length=36)
    title: str = Field(..., max_length=255)
    content: str = Field(..., max_length=100)
    tags: str = Field(..., max_length=100)
    is_public: int = Field(...)
    edit_count: int = Field(...)
    created_at_dt: str = Field(..., max_length=100)
    updated_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutDocumentsId(BaseModel):
    id: str = Field(..., max_length=100)
    uuid: str = Field(..., max_length=36)
    title: str = Field(..., max_length=255)
    content: str = Field(..., max_length=100)
    tags: str = Field(..., max_length=100)
    is_public: int = Field(...)
    edit_count: int = Field(...)
    created_at_dt: str = Field(..., max_length=100)
    updated_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetEditsIdQueryParams(BaseModel):
    """Query parameter validation for get_edits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEditsIdQueryParams(BaseModel):
    """Query parameter validation for delete_edits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAgentSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_agent_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAgentSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_agent_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for get_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
