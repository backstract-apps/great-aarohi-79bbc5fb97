from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Roles(Base):
    __tablename__ = 'roles'
    id = Column(Integer, primary_key=True, autoincrement=True )
    role_name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    is_default = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    role_id = Column(Integer, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    avatar_url = Column(String, primary_key=False )
    last_login_at = Column(String, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Projects(Base):
    __tablename__ = 'projects'
    id = Column(Integer, primary_key=True, autoincrement=True )
    owner_user_id = Column(Integer, primary_key=False )
    project_name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    start_date = Column(Date, primary_key=False )
    due_date = Column(Date, primary_key=False )
    status = Column(String, primary_key=False )
    priority = Column(String, primary_key=False )
    is_public = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class TaskStatuses(Base):
    __tablename__ = 'task_statuses'
    id = Column(Integer, primary_key=True, autoincrement=True )
    status_name = Column(String, primary_key=False )
    sort_order = Column(Integer, primary_key=False )
    is_final = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class TaskCategories(Base):
    __tablename__ = 'task_categories'
    id = Column(Integer, primary_key=True, autoincrement=True )
    category_name = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class ProjectMembers(Base):
    __tablename__ = 'project_members'
    id = Column(Integer, primary_key=True, autoincrement=True )
    project_id = Column(Integer, primary_key=False )
    user_id = Column(Integer, primary_key=False )
    member_role = Column(String, primary_key=False )
    joined_at = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )


class Tasks(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    project_id = Column(Integer, primary_key=False )
    status_id = Column(Integer, primary_key=False )
    category_id = Column(Integer, primary_key=False )
    assignee_user_id = Column(Integer, primary_key=False )
    reporter_user_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    priority = Column(String, primary_key=False )
    due_date = Column(Date, primary_key=False )
    estimated_hours = Column(Float, primary_key=False )
    completed_at = Column(String, primary_key=False )
    is_blocked = Column(Integer, primary_key=False )
    created_at = Column(String, primary_key=False )
    updated_at = Column(String, primary_key=False )
    is_deleted = Column(Integer, primary_key=False )


class Notifications(Base):
    __tablename__ = 'notifications'
    id = Column(Integer, primary_key=True, autoincrement=True )
    recipient_user_id = Column(Integer, primary_key=False )
    sender_user_id = Column(Integer, primary_key=False )
    task_id = Column(Integer, primary_key=False )
    notification_type = Column(String, primary_key=False )
    content = Column(String, primary_key=False )
    is_read = Column(Integer, primary_key=False )
    read_at = Column(String, primary_key=False )
    created_at = Column(String, primary_key=False )


