from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    owner_user_id: int = raw_data.owner_user_id
    project_name: str = raw_data.project_name
    description: str = raw_data.description
    start_date: datetime.date = raw_data.start_date
    due_date: datetime.date = raw_data.due_date
    status: str = raw_data.status
    priority: str = raw_data.priority
    is_public: int = raw_data.is_public
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "status": status,
        "due_date": due_date,
        "priority": priority,
        "is_public": is_public,
        "created_at": created_at,
        "is_deleted": is_deleted,
        "start_date": start_date,
        "updated_at": updated_at,
        "description": description,
        "project_name": project_name,
        "owner_user_id": owner_user_id,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def put_task_categories_id(db: Session, raw_data: schemas.PutTaskCategoriesId):
    id: int = raw_data.id
    category_name: str = raw_data.category_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.TaskCategories)
    query = query.filter(and_(models.TaskCategories.id == id))
    task_categories_edited_record = query.first()

    if task_categories_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "category_name": category_name,
        }.items():
            setattr(task_categories_edited_record, key, value)

        db.commit()
        db.refresh(task_categories_edited_record)

        task_categories_edited_record = (
            task_categories_edited_record.to_dict()
            if hasattr(task_categories_edited_record, "to_dict")
            else vars(task_categories_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_categories_edited_record": task_categories_edited_record},
    }
    return res


async def post_project_members(db: Session, raw_data: schemas.PostProjectMembers):
    project_id: int = raw_data.project_id
    user_id: int = raw_data.user_id
    member_role: str = raw_data.member_role
    joined_at: str = raw_data.joined_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "user_id": user_id,
        "joined_at": joined_at,
        "created_at": created_at,
        "project_id": project_id,
        "updated_at": updated_at,
        "member_role": member_role,
    }
    new_project_members = models.ProjectMembers(**record_to_be_added)
    db.add(new_project_members)
    db.commit()
    db.refresh(new_project_members)
    project_members_inserted_record = new_project_members.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_members_inserted_record": project_members_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_notifications_id(db: Session, id: int):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    notifications_one = query.first()

    notifications_one = (
        (
            notifications_one.to_dict()
            if hasattr(notifications_one, "to_dict")
            else vars(notifications_one)
        )
        if notifications_one
        else notifications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_one": notifications_one},
    }
    return res


async def post_notifications(db: Session, raw_data: schemas.PostNotifications):
    recipient_user_id: int = raw_data.recipient_user_id
    sender_user_id: int = raw_data.sender_user_id
    task_id: int = raw_data.task_id
    notification_type: str = raw_data.notification_type
    content: str = raw_data.content
    is_read: int = raw_data.is_read
    read_at: str = raw_data.read_at
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "content": content,
        "is_read": is_read,
        "read_at": read_at,
        "task_id": task_id,
        "created_at": created_at,
        "sender_user_id": sender_user_id,
        "notification_type": notification_type,
        "recipient_user_id": recipient_user_id,
    }
    new_notifications = models.Notifications(**record_to_be_added)
    db.add(new_notifications)
    db.commit()
    db.refresh(new_notifications)
    notifications_inserted_record = new_notifications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_inserted_record": notifications_inserted_record},
    }
    return res


async def put_notifications_id(db: Session, raw_data: schemas.PutNotificationsId):
    id: int = raw_data.id
    recipient_user_id: int = raw_data.recipient_user_id
    sender_user_id: int = raw_data.sender_user_id
    task_id: int = raw_data.task_id
    notification_type: str = raw_data.notification_type
    content: str = raw_data.content
    is_read: int = raw_data.is_read
    read_at: str = raw_data.read_at
    created_at: str = raw_data.created_at

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))
    notifications_edited_record = query.first()

    if notifications_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "is_read": is_read,
            "read_at": read_at,
            "task_id": task_id,
            "created_at": created_at,
            "sender_user_id": sender_user_id,
            "notification_type": notification_type,
            "recipient_user_id": recipient_user_id,
        }.items():
            setattr(notifications_edited_record, key, value)

        db.commit()
        db.refresh(notifications_edited_record)

        notifications_edited_record = (
            notifications_edited_record.to_dict()
            if hasattr(notifications_edited_record, "to_dict")
            else vars(notifications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_edited_record": notifications_edited_record},
    }
    return res


async def get_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    roles_one = query.first()

    roles_one = (
        (roles_one.to_dict() if hasattr(roles_one, "to_dict") else vars(roles_one))
        if roles_one
        else roles_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_one": roles_one},
    }
    return res


async def post_roles(db: Session, raw_data: schemas.PostRoles):
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    is_default: int = raw_data.is_default
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "role_name": role_name,
        "created_at": created_at,
        "is_default": is_default,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "description": description,
    }
    new_roles = models.Roles(**record_to_be_added)
    db.add(new_roles)
    db.commit()
    db.refresh(new_roles)
    roles_inserted_record = new_roles.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_inserted_record": roles_inserted_record},
    }
    return res


async def get_notifications(db: Session):

    query = db.query(models.Notifications)

    notifications_all = query.all()
    notifications_all = (
        [new_data.to_dict() for new_data in notifications_all]
        if notifications_all
        else notifications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_all": notifications_all},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    project_id: int = raw_data.project_id
    status_id: int = raw_data.status_id
    category_id: int = raw_data.category_id
    assignee_user_id: int = raw_data.assignee_user_id
    reporter_user_id: int = raw_data.reporter_user_id
    title: str = raw_data.title
    description: str = raw_data.description
    priority: str = raw_data.priority
    due_date: datetime.date = raw_data.due_date
    estimated_hours: float = raw_data.estimated_hours
    completed_at: str = raw_data.completed_at
    is_blocked: int = raw_data.is_blocked
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "title": title,
        "due_date": due_date,
        "priority": priority,
        "status_id": status_id,
        "created_at": created_at,
        "is_blocked": is_blocked,
        "is_deleted": is_deleted,
        "project_id": project_id,
        "updated_at": updated_at,
        "category_id": category_id,
        "description": description,
        "completed_at": completed_at,
        "estimated_hours": estimated_hours,
        "assignee_user_id": assignee_user_id,
        "reporter_user_id": reporter_user_id,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    role_id: int = raw_data.role_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    status: str = raw_data.status
    avatar_url: str = raw_data.avatar_url
    last_login_at: str = raw_data.last_login_at
    is_verified: int = raw_data.is_verified
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "role_id": role_id,
            "is_active": is_active,
            "last_name": last_name,
            "avatar_url": avatar_url,
            "created_at": created_at,
            "first_name": first_name,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "last_login_at": last_login_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_task_categories(db: Session):

    query = db.query(models.TaskCategories)

    task_categories_all = query.all()
    task_categories_all = (
        [new_data.to_dict() for new_data in task_categories_all]
        if task_categories_all
        else task_categories_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_categories_all": task_categories_all},
    }
    return res


async def post_task_categories(db: Session, raw_data: schemas.PostTaskCategories):
    category_name: str = raw_data.category_name
    description: str = raw_data.description
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "category_name": category_name,
    }
    new_task_categories = models.TaskCategories(**record_to_be_added)
    db.add(new_task_categories)
    db.commit()
    db.refresh(new_task_categories)
    task_categories_inserted_record = new_task_categories.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_categories_inserted_record": task_categories_inserted_record},
    }
    return res


async def get_task_statuses_id(db: Session, id: int):

    query = db.query(models.TaskStatuses)
    query = query.filter(and_(models.TaskStatuses.id == id))

    task_statuses_one = query.first()

    task_statuses_one = (
        (
            task_statuses_one.to_dict()
            if hasattr(task_statuses_one, "to_dict")
            else vars(task_statuses_one)
        )
        if task_statuses_one
        else task_statuses_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_statuses_one": task_statuses_one},
    }
    return res


async def post_task_statuses(db: Session, raw_data: schemas.PostTaskStatuses):
    status_name: str = raw_data.status_name
    sort_order: int = raw_data.sort_order
    is_final: int = raw_data.is_final
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "is_final": is_final,
        "created_at": created_at,
        "sort_order": sort_order,
        "updated_at": updated_at,
        "status_name": status_name,
    }
    new_task_statuses = models.TaskStatuses(**record_to_be_added)
    db.add(new_task_statuses)
    db.commit()
    db.refresh(new_task_statuses)
    task_statuses_inserted_record = new_task_statuses.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_statuses_inserted_record": task_statuses_inserted_record},
    }
    return res


async def put_task_statuses_id(db: Session, raw_data: schemas.PutTaskStatusesId):
    id: int = raw_data.id
    status_name: str = raw_data.status_name
    sort_order: int = raw_data.sort_order
    is_final: int = raw_data.is_final
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.TaskStatuses)
    query = query.filter(and_(models.TaskStatuses.id == id))
    task_statuses_edited_record = query.first()

    if task_statuses_edited_record:
        for key, value in {
            "id": id,
            "is_final": is_final,
            "created_at": created_at,
            "sort_order": sort_order,
            "updated_at": updated_at,
            "status_name": status_name,
        }.items():
            setattr(task_statuses_edited_record, key, value)

        db.commit()
        db.refresh(task_statuses_edited_record)

        task_statuses_edited_record = (
            task_statuses_edited_record.to_dict()
            if hasattr(task_statuses_edited_record, "to_dict")
            else vars(task_statuses_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_statuses_edited_record": task_statuses_edited_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    role_id: int = raw_data.role_id
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    status: str = raw_data.status
    avatar_url: str = raw_data.avatar_url
    last_login_at: str = raw_data.last_login_at
    is_verified: int = raw_data.is_verified
    is_active: int = raw_data.is_active
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    record_to_be_added = {
        "email": email,
        "status": status,
        "role_id": role_id,
        "is_active": is_active,
        "last_name": last_name,
        "avatar_url": avatar_url,
        "created_at": created_at,
        "first_name": first_name,
        "is_deleted": is_deleted,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "last_login_at": last_login_at,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    status_id: int = raw_data.status_id
    category_id: int = raw_data.category_id
    assignee_user_id: int = raw_data.assignee_user_id
    reporter_user_id: int = raw_data.reporter_user_id
    title: str = raw_data.title
    description: str = raw_data.description
    priority: str = raw_data.priority
    due_date: datetime.date = raw_data.due_date
    estimated_hours: float = raw_data.estimated_hours
    completed_at: str = raw_data.completed_at
    is_blocked: int = raw_data.is_blocked
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "due_date": due_date,
            "priority": priority,
            "status_id": status_id,
            "created_at": created_at,
            "is_blocked": is_blocked,
            "is_deleted": is_deleted,
            "project_id": project_id,
            "updated_at": updated_at,
            "category_id": category_id,
            "description": description,
            "completed_at": completed_at,
            "estimated_hours": estimated_hours,
            "assignee_user_id": assignee_user_id,
            "reporter_user_id": reporter_user_id,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def get_task_statuses(db: Session):

    query = db.query(models.TaskStatuses)

    task_statuses_all = query.all()
    task_statuses_all = (
        [new_data.to_dict() for new_data in task_statuses_all]
        if task_statuses_all
        else task_statuses_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_statuses_all": task_statuses_all},
    }
    return res


async def delete_task_statuses_id(db: Session, id: int):

    query = db.query(models.TaskStatuses)
    query = query.filter(and_(models.TaskStatuses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        task_statuses_deleted = record_to_delete.to_dict()
    else:
        task_statuses_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_statuses_deleted": task_statuses_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    owner_user_id: int = raw_data.owner_user_id
    project_name: str = raw_data.project_name
    description: str = raw_data.description
    start_date: datetime.date = raw_data.start_date
    due_date: datetime.date = raw_data.due_date
    status: str = raw_data.status
    priority: str = raw_data.priority
    is_public: int = raw_data.is_public
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "due_date": due_date,
            "priority": priority,
            "is_public": is_public,
            "created_at": created_at,
            "is_deleted": is_deleted,
            "start_date": start_date,
            "updated_at": updated_at,
            "description": description,
            "project_name": project_name,
            "owner_user_id": owner_user_id,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def get_project_members(db: Session):

    query = db.query(models.ProjectMembers)

    project_members_all = query.all()
    project_members_all = (
        [new_data.to_dict() for new_data in project_members_all]
        if project_members_all
        else project_members_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_members_all": project_members_all},
    }
    return res


async def get_project_members_id(db: Session, id: int):

    query = db.query(models.ProjectMembers)
    query = query.filter(and_(models.ProjectMembers.id == id))

    project_members_one = query.first()

    project_members_one = (
        (
            project_members_one.to_dict()
            if hasattr(project_members_one, "to_dict")
            else vars(project_members_one)
        )
        if project_members_one
        else project_members_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_members_one": project_members_one},
    }
    return res


async def put_project_members_id(db: Session, raw_data: schemas.PutProjectMembersId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    user_id: int = raw_data.user_id
    member_role: str = raw_data.member_role
    joined_at: str = raw_data.joined_at
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.ProjectMembers)
    query = query.filter(and_(models.ProjectMembers.id == id))
    project_members_edited_record = query.first()

    if project_members_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "joined_at": joined_at,
            "created_at": created_at,
            "project_id": project_id,
            "updated_at": updated_at,
            "member_role": member_role,
        }.items():
            setattr(project_members_edited_record, key, value)

        db.commit()
        db.refresh(project_members_edited_record)

        project_members_edited_record = (
            project_members_edited_record.to_dict()
            if hasattr(project_members_edited_record, "to_dict")
            else vars(project_members_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_members_edited_record": project_members_edited_record},
    }
    return res


async def delete_project_members_id(db: Session, id: int):

    query = db.query(models.ProjectMembers)
    query = query.filter(and_(models.ProjectMembers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        project_members_deleted = record_to_delete.to_dict()
    else:
        project_members_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"project_members_deleted": project_members_deleted},
    }
    return res


async def get_roles(db: Session):

    query = db.query(models.Roles)

    roles_all = query.all()
    roles_all = (
        [new_data.to_dict() for new_data in roles_all] if roles_all else roles_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_all": roles_all},
    }
    return res


async def put_roles_id(db: Session, raw_data: schemas.PutRolesId):
    id: int = raw_data.id
    role_name: str = raw_data.role_name
    description: str = raw_data.description
    is_default: int = raw_data.is_default
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at
    is_deleted: int = raw_data.is_deleted

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))
    roles_edited_record = query.first()

    if roles_edited_record:
        for key, value in {
            "id": id,
            "role_name": role_name,
            "created_at": created_at,
            "is_default": is_default,
            "is_deleted": is_deleted,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(roles_edited_record, key, value)

        db.commit()
        db.refresh(roles_edited_record)

        roles_edited_record = (
            roles_edited_record.to_dict()
            if hasattr(roles_edited_record, "to_dict")
            else vars(roles_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_edited_record": roles_edited_record},
    }
    return res


async def delete_roles_id(db: Session, id: int):

    query = db.query(models.Roles)
    query = query.filter(and_(models.Roles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        roles_deleted = record_to_delete.to_dict()
    else:
        roles_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"roles_deleted": roles_deleted},
    }
    return res


async def get_task_categories_id(db: Session, id: int):

    query = db.query(models.TaskCategories)
    query = query.filter(and_(models.TaskCategories.id == id))

    task_categories_one = query.first()

    task_categories_one = (
        (
            task_categories_one.to_dict()
            if hasattr(task_categories_one, "to_dict")
            else vars(task_categories_one)
        )
        if task_categories_one
        else task_categories_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_categories_one": task_categories_one},
    }
    return res


async def delete_task_categories_id(db: Session, id: int):

    query = db.query(models.TaskCategories)
    query = query.filter(and_(models.TaskCategories.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        task_categories_deleted = record_to_delete.to_dict()
    else:
        task_categories_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_categories_deleted": task_categories_deleted},
    }
    return res


async def delete_notifications_id(db: Session, id: int):

    query = db.query(models.Notifications)
    query = query.filter(and_(models.Notifications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        notifications_deleted = record_to_delete.to_dict()
    else:
        notifications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"notifications_deleted": notifications_deleted},
    }
    return res
