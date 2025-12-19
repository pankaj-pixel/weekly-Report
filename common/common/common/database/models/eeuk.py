from dataclasses import dataclass
from datetime import datetime

from common.database import db
from common.database.model import BaseDataModel, BaseTable
from marshmallow import Schema, fields
from psycopg2.sql import SQL, Identifier, Literal, Placeholder

'''
################################################################################
eeuk.inv_status table
################################################################################
'''


class InvStatusSchema(Schema):
    id = fields.Int()
    label = fields.Str()


@dataclass
class InvStatusModel(BaseDataModel):
    __schema__ = InvStatusSchema

    id: int
    label: str


class InvStatusTable(BaseTable):
    __db_table__ = 'inv_status'
    __db_schema__ = 'eeuk'
    __model__ = InvStatusModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
eeuk.inv_condition table
################################################################################
'''


class InvConditionSchema(Schema):
    id = fields.Int()
    label = fields.Str()


@dataclass
class InvConditionModel(BaseDataModel):
    __schema__ = InvConditionSchema

    id: int
    label: str


class InvConditionTable(BaseTable):
    __db_table__ = 'inv_condition'
    __db_schema__ = 'eeuk'
    __model__ = InvConditionModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
eeuk.inv_items table
################################################################################
'''


class InvItemsSchema(Schema):
    id = fields.Int()
    product_id = fields.Int(data_key='productId')
    serial_number = fields.Str(data_key='serialNumber')
    status_id = fields.Int(data_key='statusId')
    condition_id = fields.Int(data_key='conditionId')
    acquired_date = fields.DateTime(data_key='acquiredDate')
    retired_date = fields.DateTime(allow_none=True, data_key='retiredDate')
    purchase_price = fields.Number(allow_none=True, data_key='purchasePrice')
    current_value = fields.Number(allow_none=True, data_key='currentPrice')
    location = fields.Str(allow_none=True)
    notes = fields.Str(allow_none=True)
    owner_id = fields.Int(data_key='ownerId')
    attachments = fields.Raw(allow_none=True)


@dataclass
class InvItemsModel(BaseDataModel):
    __schema__ = InvItemsSchema

    id: int
    product_id: int
    serial_number: str
    status_id: int
    condition_id: int
    acquired_date: datetime
    retired_date: datetime
    purchase_price: float
    current_value: float
    location: str
    notes: str
    owner_id: int
    attachments: str


class InvItemsTable(BaseTable):
    __db_table__ = 'inv_items'
    __db_schema__ = 'eeuk'
    __model__ = InvItemsModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
eeuk.inv_products table
################################################################################
'''


class InvProductsSchema(Schema):
    id = fields.Int()
    manufacturer_id = fields.Int(data_key='manufacturerId')
    name = fields.Str()
    code = fields.Str()
    description = fields.Str(allow_none=True)


@dataclass
class InvProductsModel(BaseDataModel):
    __schema__ = InvProductsSchema

    id: int
    manufacturer_id: int
    name: str
    code: str
    description: str


class InvProductsTable(BaseTable):
    __db_table__ = 'inv_products'
    __db_schema__ = 'eeuk'
    __model__ = InvProductsModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
eeuk.inv_manufacturers table
################################################################################
'''


class InvManufacturersSchema(Schema):
    id = fields.Int()
    name = fields.Str()


@dataclass
class InvManufacturersModel(BaseDataModel):
    __schema__ = InvManufacturersSchema

    id: int
    name: str


class InvManufacturersTable(BaseTable):
    __db_table__ = 'inv_manufacturers'
    __db_schema__ = 'eeuk'
    __model__ = InvManufacturersModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
eeuk.inv_owners table
################################################################################
'''


class InvOwnersSchema(Schema):
    id = fields.Int()
    first_name = fields.Str(data_key='firstName')
    last_name = fields.Str(data_key='lastName')
    job_title = fields.Str(data_key='jobTitle')
    organisation = fields.Str()
    email = fields.Str()
    primary_phone = fields.Str(data_key='primaryPhone')
    phone_2 = fields.Str(data_key='phone2')
    phone_3 = fields.Str(data_key='phone3')
    address = fields.Str()
    postcode = fields.Str()
    notes = fields.Str()


@dataclass
class InvOwnersModel(BaseDataModel):
    __schema__ = InvOwnersSchema

    id: int
    first_name: str
    last_name: str
    job_title: str
    organisation: str
    email: str
    primary_phone: str
    phone_2: str
    phone_3: str
    address: str
    postcode: str
    notes: str


class InvOwnersTable(BaseTable):
    __db_table__ = 'inv_owners'
    __db_schema__ = 'eeuk'
    __model__ = InvOwnersModel
    __auto_generated_columns__ = ['id']


'''
################################################################################
eeuk.inv_items_vw view
################################################################################
'''


class InvItemsVwSchema(Schema):
    id = fields.Int()
    serial_number = fields.Str(data_key='serialNumber')
    acquired_date = fields.DateTime(data_key='acquiredDate')
    retired_date = fields.DateTime(allow_none=True, data_key='retiredDate')
    purchase_price = fields.Number(allow_none=True, data_key='purchasePrice')
    current_value = fields.Number(allow_none=True, data_key='currentPrice')
    location = fields.Str(allow_none=True)
    notes = fields.Str(allow_none=True)
    attachments = fields.Raw(allow_none=True)

    product_id = fields.Int(data_key='productId')
    product_name = fields.Str(data_key='productName')
    product_code = fields.Str(data_key='productCode')
    product_description = fields.Str(
        allow_none=True, data_key='productDescription')

    manufacturer_id = fields.Int(data_key='manufacturerId')
    manufacturer_name = fields.Str(data_key='manufacturerName')

    owner_id = fields.Int(data_key='ownerId')
    owner_first_name = fields.Str(data_key='ownerFirstName')
    owner_last_name = fields.Str(data_key='ownerLastName')
    owner_job_title = fields.Str(allow_none=True, data_key='ownerJobTitle')
    owner_organisation = fields.Str(
        allow_none=True, data_key='ownerOrganistation')
    owner_email = fields.Str(allow_none=True, data_key='ownerEmail')
    owner_primary_phone = fields.Str(data_key='ownerPrimaryPhone')
    owner_phone_2 = fields.Str(allow_none=True, data_key='ownerPhone2')
    owner_phone_3 = fields.Str(allow_none=True, data_key='ownerPhone3')
    owner_address = fields.Str(allow_none=True, data_key='ownerAddress')
    owner_postcode = fields.Str(data_key='ownerPostcode')
    owner_notes = fields.Str(allow_none=True, data_key='ownerNotes')

    status_id = fields.Int(data_key='statusId')
    status_label = fields.Str(data_key='statusLabel')

    condition_id = fields.Int(data_key='conditionId')
    condition_label = fields.Str(data_key='conditionLabel')


@dataclass
class InvItemsVwModel(BaseDataModel):
    __schema__ = InvItemsVwSchema

    id: int
    product_id: int
    serial_number: str
    status_id: int
    condition_id: int
    acquired_date: datetime
    retired_date: datetime
    purchase_price: float
    current_value: float
    location: str
    notes: str
    owner_id: int
    attachments: str

    product_id: int
    product_name: str
    product_code: str
    product_description: str

    manufacturer_id: int
    manufacturer_name: str

    owner_id: int
    owner_first_name: str
    owner_last_name: str
    owner_job_title: str
    owner_organisation: str
    owner_email: str
    owner_primary_phone: str
    owner_phone_2: str
    owner_phone_3: str
    owner_address: str
    owner_postcode: str
    owner_notes: str

    status_id: int
    status_label: str

    condition_id: int
    condition_label: str


class InvItemsView(BaseTable):
    __db_table__ = 'inv_items_vw'
    __db_schema__ = 'eeuk'
    __model__ = InvItemsVwModel

    def insert_by_label(self, binds):
        fields = [
            'serial_number'
            'acquired_date'
            'product_name'
            'product_code'
            'status_label'
            'condition_label'
            'owner_first_name'
            'owner_last_name'
        ]
        sql = SQL('').join([
            SQL('SELECT eeuk.insert_item_by_labels('),
            SQL(', ').join([
                Placeholder(name=field) for field in fields
            ]),
            SQL(')')
        ])
        result = db.insert_with_return(sql, binds)
        return [row for row in result]


'''
################################################################################
eeuk.inv_products_vw view
################################################################################
'''


class InvProductsVwSchema(Schema):
    id = fields.Int()
    manufacturer_id = fields.Int(data_key='manufacturerId')
    manufacturer_name = fields.Str(data_key='manufacturerName')
    name = fields.Str()
    code = fields.Str()
    description = fields.Str(allow_none=True)


@dataclass
class InvProductsVwModel(BaseDataModel):
    __schema__ = InvProductsVwSchema

    id: int
    manufacturer_id: int
    manufacturer_name: str
    name: str
    code: str
    description: str


class InvProductsView(BaseTable):
    __db_table__ = 'inv_products_vw'
    __db_schema__ = 'eeuk'
    __model__ = InvProductsVwModel
    __auto_generated_columns__ = ['id']
