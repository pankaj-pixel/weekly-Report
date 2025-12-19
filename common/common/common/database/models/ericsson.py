import logging
from dataclasses import dataclass

from common.database.model import BaseDataModel, BaseTable
from marshmallow import Schema, fields

'''
################################################################################
nokia.parameter_enumeration table
################################################################################
'''


class EricssonGsmCallTestSchema(Schema):

    csr = fields.Str()
    BSC_NAME = fields.Str()
    SITE_NAME = fields.Str()
    TG_NAME = fields.Str()
    CELL_NAME = fields.Str()
    CI = fields.Str()
    BSIC = fields.Str()
    BCCHNO = fields.Str()


@dataclass
class EricssonGsmCallTestModel(BaseDataModel):
    __schema__ = EricssonGsmCallTestSchema

    csr: str
    BSC_NAME: str
    SITE_NAME: str
    TG_NAME: str
    CELL_NAME: str
    CI: str
    BSIC: str
    BCCHNO: str


class EricssonGsmCallTestView(BaseTable):
    __db_table__ = 'txmig_gsm_call_test_vw'
    __db_schema__ = 'ericsson'
    __model__ = EricssonGsmCallTestModel
