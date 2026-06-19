from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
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




class Sales(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, autoincrement=True)
    stock_block_id = Column(Integer, nullable=True)
    stock_item_id = Column(Integer, nullable=True)
    executive_user_id = Column(Integer, nullable=True)
    quantity_sold = Column(Integer)
    sale_confirmed_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class StockBlocks(Base):
    __tablename__ = "stock_blocks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    stock_item_id = Column(Integer, nullable=True)
    executive_user_id = Column(Integer, nullable=True)
    blocked_quantity = Column(Integer)
    status = Column(String)
    blocked_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    resolved_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class StockItems(Base):
    __tablename__ = "stock_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    product_name = Column(String)
    sku = Column(String, nullable=True)
    category = Column(String, nullable=True)
    total_quantity = Column(Integer)
    blocked_quantity = Column(Integer)
    added_by_admin_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserProfiles(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    full_name = Column(String, nullable=True)
    role = Column(String)
    is_active = Column(Integer, nullable=True)
    created_by_admin_id = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


