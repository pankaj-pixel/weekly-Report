import ipaddress
import logging
import re
from copy import deepcopy

import petl as etl
from common.customers.tefuk.ciq.schemautils import build_schema
from common.customers.tefuk.ciq.tssd import TSSD_INPUT_SCHEMAS
from common.customers.tefuk.constants import (ALLOWED_SHEET_NAMES,
                                              NOT_NONE_FIELD)
from openpyxl import load_workbook

logger = logging.getLogger('tefuk')

CIQ_TYPES = {
    'full': None,
    'radio': None,
    'transport': None
}

ALL_SCHEMAS = [*TSSD_INPUT_SCHEMAS]


def find_row_schema(headers):
    headers_set = set(headers)
    for schema_class in ALL_SCHEMAS:
        meta = schema_class().data_keys
        meta_set = set(meta)
        if headers_set.issubset(meta_set):
            return deepcopy(schema_class)

    # logger.info(f'Sheet headers={headers}')
    msg = f'Input sheet cannot be matched to TSSD meta: {headers}'
    # logger.error(msg)

    return None


class CIQRow:
    TYPE = 'row'

    def __init__(self, row_data):
        self.row_data = row_data


class CIQSiteRow(CIQRow):
    TYPE = 'site'


class CIQCellRow(CIQRow):
    TYPE = 'cell'


class CIQSiteCellRow(CIQRow):
    TYPE = 'site/cell'


class CIQSheet:
    def __init__(self, parser, sheet):
        self.parser = parser
        self.sheet = sheet
        self.rows = self._process()

    def _process(self):
        raw_data = self.parser.parse(self.sheet)

        data = []
        for row in raw_data:
            sanitised_data = self._sanitise_data(row)
            data.append(sanitised_data)

        return data

    def _sanitise_data(self, data):
        sanitised = {
            field.strip(): self._sanitise_value(value)
            for field, value in data.items()
            if value is not None and value != ''
        }
        return sanitised

    def _sanitise_value(self, value):
        if isinstance(value, str):
            return value.strip()
        return value


class CIQTemplate:
    def __init__(self, filename, ciq_type, rules):
        self.filename = filename
        self.type = ciq_type
        self.rules = rules
        self.schema_class = None
        self.raw_data = self._extract()
        self.data = self._transform(self.raw_data)
        # logger.debug(f'CIQ DATA: {self.data}')
        self.data = self._apply_rules()

    def _extract(self):
        logger.debug('Extracting raw data from CIQ...')
        data = self._parse_file(self.filename)
        return data

    def _parse_file(self, filename):
        logger.debug('Parsing CIQ data...')
        not_none_fields = {item[0]: item[1] for item in ALLOWED_SHEET_NAMES}
        sheets = [
            sheet for sheet in self._sheets()
            if sheet in not_none_fields.keys()
        ]

        ciq_data = {}

        for sheet in sheets:
            not_none_field = not_none_fields.get(sheet, NOT_NONE_FIELD)
            parser = CIQSheetParser(
                filename, sheet, not_none_field=not_none_field)
            ciq_sheet = CIQSheet(parser, sheet)
            ciq_data.update({sheet: ciq_sheet.rows})

        return ciq_data

    def _sheets(self):
        workbook = load_workbook(filename=self.filename, data_only=True)
        return workbook.sheetnames

    def _transform(self, data):
        logger.debug('Transforming CIQ data...')
        transformed = {}
        for sheet in data:
            sheet_data = []
            for row in data[sheet]:
                headers = row.keys()
                schema_class = find_row_schema(headers)
                if schema_class is None:
                    schema_class = build_schema(row, name='DynamicSchema')

                self.schema_class = schema_class

                row_schema = schema_class()
                logger.info(
                    f'Row of sheet {sheet} matches schema: '
                    f'{row_schema.version}')

                transformed_row = row_schema.load(row)
                sheet_data.append(transformed_row)

            transformed.update({sheet: sheet_data})

        return transformed

    def _apply_rules(self):
        logger.debug('Applying rules to CIQ data...')
        updated = {}
        for sheet in self.data:
            sheet_data = []
            for row in self.data[sheet]:
                updated_row = {**row}
                original_row = {**row}

                rules = [
                    rule for rule in self.rules
                    if rule.TARGET_ID in row or
                    rule.DONOR_ID in row
                ]

                for Rule in rules:
                    rule = Rule(original_row, self.schema_class)
                    self.schema_class = rule.schema_class
                    if rule.result is not None:
                        updated_row.update(rule.result)

                sheet_data.append(updated_row)

            updated.update({sheet: sheet_data})

        return updated


class CIQSheetParser:
    def __init__(self, filename, sheetname, not_none_field=NOT_NONE_FIELD):
        self.filename = filename
        self.not_none_field = not_none_field
        self.sheetname = sheetname
        self.workbook = self._open_workbook()
        self.min_row = self.row_by_fieldname(
            self.sheetname, self.not_none_field)

    def row_by_fieldname(self, sheetname, fieldname):
        ws = self.workbook[sheetname]
        for row in ws.iter_rows():
            for cell in row:
                if re.search(fieldname, str(cell.value)):
                    return cell.row
        return -1

    def parse(self, sheetname):
        logger.info(
            f'Parsing sheet: file={self.filename}, sheet="{sheetname}" '
            f'not_none_field={self.not_none_field}'
        )

        raw_table = etl.io.xlsx.fromxlsx(
            self.filename, sheet=sheetname, data_only=True,
            min_row=self.min_row)
        edited_table = etl.selectnotnone(raw_table, self.not_none_field)

        data = etl.dicts(edited_table)
        return data

        sheet = self.workbook[sheetname]
        data = {}
        for cell in cells:
            cell_value = self._process_cell(cell, sheet)
            logger.debug('Parsed cell {} with value {} for par {}'.format(
                cell, cell_value, cells[cell]
            ))
            data.update({cells[cell]: cell_value})
        return data

    def _process_cell(self, cell, sheet):
        if self._is_merged(sheet, cell):
            cell_value = self._merged_cell_value(sheet, cell)
            return cell_value
        else:
            cell_value = sheet[cell].value
            cell_type = sheet[cell].data_type
            regexp = r'([0-9]{1,3}\.){3}[0-9]{1,3}'
            if cell_type == 's':
                cell_value = cell_value.strip()
                if re.match(regexp, cell_value):
                    cell_value = ipaddress.IPv4Address(cell_value)
            return cell_value

    def _open_workbook(self):
        return load_workbook(
            filename=self.filename, data_only=True)

    def _is_merged(self, ws, cell):
        for range in ws.merged_cells.ranges:
            if cell in range:
                return True
        return False

    def _merged_cell_value(self, ws, cell):
        for range in ws.merged_cells.ranges:
            if cell in range:
                merged_cell = ws.cell(range.min_row, range.min_col)
                return merged_cell.value
        return None


class CIQTransformer:
    def __init__(self, schema_class):
        self.schema_class = schema_class
        self.schema = self.schema_class()

    @ property
    def internal(self, rows):
        return self.schema.load(rows, many=True)

    @ property
    def external(self, rows):
        return self.schema.dump(rows, many=True)
