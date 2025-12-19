import ipaddress
import logging
import re

import common.utils.validation as validation
import petl as etl
from common.utils.defaults import null_values as nulls
from openpyxl import load_workbook
from openpyxl.utils.exceptions import InvalidFileException, SheetTitleException


class SimpleParser:
    def __init__(self, filename):
        self.filename = filename
        self._open_workbook()

    def parse_sheet(self, sheet_name=None, sheet_id=None, cells={}):
        if sheet_name is None and sheet_id is None:
            return {}

        if sheet_name is None:
            sheet_name = self.workbook.sheetnames[sheet_id]

        sheet = self.workbook[sheet_name]
        data = {}
        for cell in cells:
            cell_value = self._process_cell(cell, sheet)
            logging.debug('Parsed cell {} with value {} for par {}'.format(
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
        self.workbook = load_workbook(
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


class XlReader(object):
    @property
    def worksheet(self):
        return self._worksheet

    @worksheet.setter
    def worksheet(self, value):
        self._worksheet = value

    @worksheet.deleter
    def worksheet(self):
        del self._worksheet

    @property
    def headers(self):
        return self._headers

    @headers.setter
    def headers(self, value):
        self._headers = value

    @headers.deleter
    def headers(self):
        del self._headers

    def __init__(self, filename, mapper={}, matcher={}):
        self.workbook = load_workbook(filename=filename, data_only=True)
        self.mapper = mapper
        self.matcher = matcher

    def sheet(self, sheet):
        try:
            self.worksheet = self.workbook[sheet]
        except KeyError as e:
            logging.debug(str(e))
            logging.warning(
                'Sheet name \"{}\" does not exist - trying \"Sheet1\"'.format(sheet))
            try:
                self.worksheet = self.workbook['Sheet1']
            except KeyError as e:
                logging.debug(str(e))
                logging.warning(
                    'Sheet name \"Sheet1\" does not exist - trying sheet[0]'.format(sheet))
                if len(self.workbook.sheetnames) > 0:
                    self.worksheet = self.workbook[self.workbook.sheetnames[0]]
                else:
                    return {}

        self.headers = self.get_headers()
        data = self.get_data()
        return data

    def get_headers(self):
        headers = {}
        for col in self.worksheet.iter_cols(min_row=1,
                                            max_row=1,
                                            max_col=self.worksheet.max_column):
            for cell in col:
                if cell.value != None:
                    headers[cell.col_idx] = validation.clean_value(cell.value)
        return headers

    def get_data(self):
        return self.rows()

    def rows(self):
        data = []
        for row in self.worksheet.iter_rows(min_row=2,
                                            max_row=self.worksheet.max_row,
                                            max_col=self.worksheet.max_column):
            rowdata = self.row(row)
            if len(rowdata) != 0:
                data.append(rowdata)
        return data

    def row(self, row):
        parameters = {}
        for cell in row:
            if self.valid_cell(cell):
                header = self.headers[cell.col_idx]
                if self.mapped(header):
                    parameter = self.mapped_parameters(
                        header, validation.clean_value(cell.value))
                    parameters.update(parameter)
                else:
                    parameters[header] = validation.clean_value(cell.value)
        return parameters

    def valid_cell(self, cell):
        if validation.clean_value(cell.value) in nulls:
            return False
        if cell.col_idx not in self.headers:
            return False
        if self.headers[cell.col_idx] is None:
            return False
        return True

    def mapped(self, header):
        if header in self.mapper:
            return True
        return False

    def mapped_parameters(self, header, value):
        parameters = {}
        for mappedname in self.mapper[header]:
            parameters[mappedname] = value
        return parameters

    def scan_sheet(self, sheet):
        self.worksheet = self.workbook[sheet]
        max_col = self.worksheet.max_column
        max_row = self.worksheet.max_row
        logging.debug(
            'Scanning sheet \"{}\" to {}:{}...'.format(
                sheet,
                max_col,
                max_row
            )
        )
        data = []
        parameters = {}
        for row in self.worksheet.iter_rows(min_row=1,
                                            max_row=max_row,
                                            max_col=max_col):
            for cell in row:
                is_ranged = False
                end = -1
                if validation.clean_value(cell.value) in self.matcher:
                    if self.merged_cell(cell) > 0:
                        value = self.search_right_and_down(row,
                                                           self.matcher[validation.clean_value(
                                                               cell.value)],
                                                           end)
                        if self.mapped(cell.value.strip()):
                            parameters = self.mapped_parameters(
                                validation.clean_value(cell.value), value)
                            parameters.update(parameters)
                        else:
                            parameters[cell.value.strip()] = value
                    else:
                        value = self.search_right(
                            row, self.matcher[validation.clean_value(cell.value)])
                        if self.mapped(cell.value.strip()):
                            parameters = self.mapped_parameters(
                                validation.clean_value(cell.value), value)
                            parameters.update(parameters)
                        else:
                            parameters[validation.clean_value(
                                cell.value)] = value
                    if value is not None:
                        logging.info('Matched: {}={}'.format(
                            validation.clean_value(cell.value), value))
                        self.matcher.pop(validation.clean_value(cell.value))
        data.append(parameters)
        return data

    def merged_cell(self, cell):
        for range in self.worksheet.merged_cells.ranges:
            if (range.min_row == cell.row and
                    range.min_col == cell.col_idx):
                return range.max_row
        return -1

    def search_right(self, row, regex):
        for cell in row:
            if re.search(regex, str(validation.clean_value(cell.value))):
                return validation.clean_value(cell.value)
        return None

    def search_right_and_down(self, row, regex, end):
        result = []
        for cell in row:
            if re.match(regex, str(validation.clean_value(cell.value))):
                for col in self.worksheet.iter_cols(min_col=cell.col_idx,
                                                    max_col=cell.col_idx,
                                                    min_row=int(cell.row),
                                                    max_row=int(end)):
                    for col_cell in col:
                        if validation.clean_value(col_cell.value) not in nulls:
                            result.append(
                                validation.clean_value(col_cell.value))
        return result

    def scan_sheet_by_col(self, sheet, key_col=0, val_col=1):
        self.worksheet = self.workbook[sheet]
        max_col = self.worksheet.max_column
        max_row = self.worksheet.max_row
        logging.debug(
            'Scanning sheet \"{}\" to {}:{}...Keys on {}, Values on {}'.format(
                sheet,
                max_col,
                max_row,
                key_col,
                val_col
            )
        )

        data = []
        parameters = {}
        for row in self.worksheet.iter_rows(min_row=1,
                                            max_row=max_row,
                                            max_col=max_col):
            key_cell = row[key_col]
            if validation.clean_value(key_cell.value) in self.matcher:
                val_cell = row[val_col]
                regex = self.matcher[validation.clean_value(key_cell.value)]
                if re.search(regex, str(validation.clean_value(val_cell.value))):
                    value = validation.clean_value(val_cell.value)
                    if value is not None:
                        if self.mapped(key_cell.value.strip()):
                            parameters = self.mapped_parameters(
                                validation.clean_value(key_cell.value), value)
                            parameters.update(parameters)
                        else:
                            parameters[validation.clean_value(
                                key_cell.value)] = value
                        logging.info('Matched: {}={}'.format(
                            validation.clean_value(key_cell.value), value))
                        self.matcher.pop(
                            validation.clean_value(key_cell.value))
        data.append(parameters)
        return data


class XlEtl(object):
    @property
    def worksheet(self):
        return self._worksheet

    @worksheet.setter
    def worksheet(self, value):
        self._worksheet = value

    @property
    def min_row(self):
        return self._min_row

    @min_row.setter
    def min_row(self, value):
        self._min_row = value

    def __init__(self, filename, mapper={}, matcher={}):
        self.filename = filename
        self.mapper = mapper
        self.matcher = matcher

    def data(self, not_none_field='CSR'):
        logging.debug('ETL Data: file={}, sheet={}'.format(
            self.filename, self.worksheet))
        base_table = etl.io.xlsx.fromxlsx(
            self.filename, sheet=self.worksheet, data_only=True,
            min_row=self.min_row)
        edited_table = etl.selectnotnone(base_table, not_none_field)
        data = etl.dicts(edited_table)
        return data

    def get_row_by_fieldname(self, fieldname):
        try:
            wb = load_workbook(self.filename, data_only=True)
            ws = wb[self.worksheet]
            for row in ws.iter_rows():
                for cell in row:
                    if re.search(fieldname, str(cell.value)):
                        return cell.row
        except Exception as error:
            raise Exception({str(error)})

        return -1
