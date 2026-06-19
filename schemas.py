from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Sales(BaseModel):
    stock_block_id: Optional[Union[int, float]]=None
    stock_item_id: Optional[Union[int, float]]=None
    executive_user_id: Optional[Union[int, float]]=None
    quantity_sold: int
    sale_confirmed_at_dt: Optional[Any]=None


class ReadSales(BaseModel):
    stock_block_id: Optional[Union[int, float]]=None
    stock_item_id: Optional[Union[int, float]]=None
    executive_user_id: Optional[Union[int, float]]=None
    quantity_sold: int
    sale_confirmed_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StockBlocks(BaseModel):
    stock_item_id: Optional[Union[int, float]]=None
    executive_user_id: Optional[Union[int, float]]=None
    blocked_quantity: int
    status: str
    blocked_at_dt: Optional[Any]=None
    resolved_at_dt: Optional[Any]=None


class ReadStockBlocks(BaseModel):
    stock_item_id: Optional[Union[int, float]]=None
    executive_user_id: Optional[Union[int, float]]=None
    blocked_quantity: int
    status: str
    blocked_at_dt: Optional[Any]=None
    resolved_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StockItems(BaseModel):
    product_name: str
    sku: Optional[str]=None
    category: Optional[str]=None
    total_quantity: int
    blocked_quantity: int
    added_by_admin_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadStockItems(BaseModel):
    product_name: str
    sku: Optional[str]=None
    category: Optional[str]=None
    total_quantity: int
    blocked_quantity: int
    added_by_admin_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: str
    is_active: Optional[Union[int, float]]=None
    created_by_admin_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: str
    is_active: Optional[Union[int, float]]=None
    created_by_admin_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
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



class PostSales(BaseModel):
    stock_block_id: Optional[int]=None
    stock_item_id: Optional[int]=None
    executive_user_id: Optional[int]=None
    quantity_sold: int = Field(...)
    sale_confirmed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSalesId(BaseModel):
    id: str = Field(..., max_length=100)
    stock_block_id: Optional[int]=None
    stock_item_id: Optional[int]=None
    executive_user_id: Optional[int]=None
    quantity_sold: int = Field(...)
    sale_confirmed_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStockBlocks(BaseModel):
    stock_item_id: Optional[int]=None
    executive_user_id: Optional[int]=None
    blocked_quantity: int = Field(...)
    status: str = Field(..., max_length=50)
    blocked_at_dt: Optional[str]=None
    resolved_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStockBlocksId(BaseModel):
    id: str = Field(..., max_length=100)
    stock_item_id: Optional[int]=None
    executive_user_id: Optional[int]=None
    blocked_quantity: int = Field(...)
    status: str = Field(..., max_length=50)
    blocked_at_dt: Optional[str]=None
    resolved_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostStockItems(BaseModel):
    product_name: str = Field(..., max_length=255)
    sku: Optional[str]=None
    category: Optional[str]=None
    total_quantity: int = Field(...)
    blocked_quantity: int = Field(...)
    added_by_admin_id: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStockItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    product_name: str = Field(..., max_length=255)
    sku: Optional[str]=None
    category: Optional[str]=None
    total_quantity: Union[int, float] = Field(...)
    blocked_quantity: Union[int, float] = Field(...)
    added_by_admin_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: str = Field(..., max_length=50)
    is_active: Optional[Union[int, float]]=None
    created_by_admin_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    role: str = Field(..., max_length=50)
    is_active: Optional[Union[int, float]]=None
    created_by_admin_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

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


class GetSalesIdQueryParams(BaseModel):
    """Query parameter validation for get_sales_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSalesIdQueryParams(BaseModel):
    """Query parameter validation for delete_sales_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStockBlocksIdQueryParams(BaseModel):
    """Query parameter validation for get_stock_blocks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStockBlocksIdQueryParams(BaseModel):
    """Query parameter validation for delete_stock_blocks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStockItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_stock_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStockItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_stock_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
