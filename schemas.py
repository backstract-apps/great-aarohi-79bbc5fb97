from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Roles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    avatar_url: Optional[str]=None
    last_login_at: Optional[Any]=None
    is_verified: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadUsers(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    avatar_url: Optional[str]=None
    last_login_at: Optional[Any]=None
    is_verified: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    owner_user_id: Optional[int]=None
    project_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadProjects(BaseModel):
    owner_user_id: Optional[int]=None
    project_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[datetime.date]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class TaskStatuses(BaseModel):
    status_name: Optional[str]=None
    sort_order: Optional[int]=None
    is_final: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadTaskStatuses(BaseModel):
    status_name: Optional[str]=None
    sort_order: Optional[int]=None
    is_final: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskCategories(BaseModel):
    category_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadTaskCategories(BaseModel):
    category_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ProjectMembers(BaseModel):
    project_id: Optional[int]=None
    user_id: Optional[int]=None
    member_role: Optional[str]=None
    joined_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadProjectMembers(BaseModel):
    project_id: Optional[int]=None
    user_id: Optional[int]=None
    member_role: Optional[str]=None
    joined_at: Optional[Any]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    project_id: Optional[int]=None
    status_id: Optional[int]=None
    category_id: Optional[int]=None
    assignee_user_id: Optional[int]=None
    reporter_user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[datetime.date]=None
    estimated_hours: Optional[float]=None
    completed_at: Optional[Any]=None
    is_blocked: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None


class ReadTasks(BaseModel):
    project_id: Optional[int]=None
    status_id: Optional[int]=None
    category_id: Optional[int]=None
    assignee_user_id: Optional[int]=None
    reporter_user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[datetime.date]=None
    estimated_hours: Optional[float]=None
    completed_at: Optional[Any]=None
    is_blocked: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    is_deleted: Optional[int]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    recipient_user_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    task_id: Optional[int]=None
    notification_type: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    read_at: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadNotifications(BaseModel):
    recipient_user_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    task_id: Optional[int]=None
    notification_type: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    read_at: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProjects(BaseModel):
    owner_user_id: Optional[int]=None
    project_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutTaskCategoriesId(BaseModel):
    id: Optional[int]=None
    category_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjectMembers(BaseModel):
    project_id: Optional[int]=None
    user_id: Optional[int]=None
    member_role: Optional[str]=None
    joined_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    recipient_user_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    task_id: Optional[int]=None
    notification_type: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    read_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: Optional[int]=None
    recipient_user_id: Optional[int]=None
    sender_user_id: Optional[int]=None
    task_id: Optional[int]=None
    notification_type: Optional[str]=None
    content: Optional[str]=None
    is_read: Optional[int]=None
    read_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostRoles(BaseModel):
    role_name: Optional[str]=None
    description: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    project_id: Optional[int]=None
    status_id: Optional[int]=None
    category_id: Optional[int]=None
    assignee_user_id: Optional[int]=None
    reporter_user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[Any]=None
    estimated_hours: Optional[Any]=None
    completed_at: Optional[str]=None
    is_blocked: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    avatar_url: Optional[str]=None
    last_login_at: Optional[str]=None
    is_verified: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PostTaskCategories(BaseModel):
    category_name: Optional[str]=None
    description: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskStatuses(BaseModel):
    status_name: Optional[str]=None
    sort_order: Optional[int]=None
    is_final: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskStatusesId(BaseModel):
    id: Optional[int]=None
    status_name: Optional[str]=None
    sort_order: Optional[int]=None
    is_final: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    role_id: Optional[int]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    status: Optional[str]=None
    avatar_url: Optional[str]=None
    last_login_at: Optional[str]=None
    is_verified: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Optional[int]=None
    project_id: Optional[int]=None
    status_id: Optional[int]=None
    category_id: Optional[int]=None
    assignee_user_id: Optional[int]=None
    reporter_user_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[Any]=None
    estimated_hours: Optional[Any]=None
    completed_at: Optional[str]=None
    is_blocked: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: Optional[int]=None
    owner_user_id: Optional[int]=None
    project_name: Optional[str]=None
    description: Optional[str]=None
    start_date: Optional[Any]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    is_public: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True



class PutProjectMembersId(BaseModel):
    id: Optional[int]=None
    project_id: Optional[int]=None
    user_id: Optional[int]=None
    member_role: Optional[str]=None
    joined_at: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutRolesId(BaseModel):
    id: Optional[int]=None
    role_name: Optional[str]=None
    description: Optional[str]=None
    is_default: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None
    is_deleted: Optional[int]=None

    class Config:
        from_attributes = True

