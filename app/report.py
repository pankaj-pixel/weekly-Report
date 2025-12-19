import logging
import os

import openpyxl

logger = logging.getLogger('reporting')

LWD = '/tmp/reporting'

try:
    os.makedirs(LWD)
except Exception:
    pass


DEFAULT_FONT_COLOUR = '00000000'
DEFAULT_FONT_NAME = 'Arial'
DEFAULT_FONT_SIZE = 10
DEFAULT_FILL_STYLE = 'solid'
DEFAULT_FILL_COLOUR = '00D9D9D9'


GENESIS_FONT = 'Century Gothic'
GENESIS_PRIMARY_COLOUR = '003EB7C7'
WHITE = '00FFFFFF'
BLACK = '00000000'


def genesis_standard_header():
    style = Style('genesis_standard_header')
    style.font(color=WHITE, name=GENESIS_FONT, size=10)
    style.fill(color=GENESIS_PRIMARY_COLOUR)
    return style


def genesis_vertical_header():
    style = Style('genesis_vertical_header')
    style.font(color='00FFFFFF', name=GENESIS_FONT, size=10)
    style.fill(color=GENESIS_PRIMARY_COLOUR)
    style.alignment(angle=90)
    return style


def genesis_standard_data():
    style = Style('genesis_standard_data')
    style.font(color=BLACK, name=GENESIS_FONT, size=10)
    return style


class Report(object):
    def __init__(self, title, sections=[], styles=[]):
        self.title = title
        self.sections = sections
        self.styles = styles
        logger.debug('Created report {}'.format(self.title))

    def add_section(self, section):
        logger.debug('Adding section {}'.format(section.label))
        self.sections.append(section)

    def add_style(self, style):
        style_names = [x.style.name for x in self.styles]
        if style.style.name not in style_names:
            self.styles.append(style)

    def format(self):
        self.add_style_to_wb()
        self.format_sections()

    def add_style_to_wb(self):
        for style in self.styles:
            logger.debug('Adding style to workbook {}'.format(style.label))
            self.wb.add_named_style(style.style)

    def format_sections(self):
        for section in self.sections:
            logger.debug('Styling section {}'.format(section.label))
            self.format_section(section)

    def format_section(self, section):
        if section.has_content():
            ws = self.wb[section.label]
            self.conceal_columns(ws, section.concealed_columns)
            self.format_rows(ws, section)
            section.advanced_style.do(ws)
            self.column_widths(ws, start=section.first_data_row)
            ws.freeze_panes = section.freezepane

    def format_rows(self, ws, section):
        logger.debug('Setting Font & Colour...')
        for row in ws:
            for cell in row:
                section.style(cell)
                section.number_format(cell)

    def get_data(self):
        for section in self.sections:
            section.data()

    def create_report(self):
        self.wb = openpyxl.Workbook()
        ws = self.wb.active
        self.wb.remove(ws)
        self.create_sections()

    def create_sections(self):
        for section in self.sections:
            if section.has_content():
                logger.debug('Creating worksheet {}'.format(section.label))
                ws = self.wb.create_sheet(title=section.label)
                headers = [x for x in section.data[0]]
                ws.append(headers)
                self.create_data(ws, section)

#    def create_data(self, ws, section):
#        for row in section.data:
#            row_data = [row[x] for x in row]
#            ws.append(row_data)

   


    def create_data(self, ws, section):
        headers = list(section.data[0].keys())
        header_len = len(headers)
        for i, row in enumerate(section.data, start=1):
            row_data = [row.get(h) for h in headers]
            if len(row_data) != header_len:
                logger.error(
                    "Header/Data mismatch in section '%s' at row %d | "
                    "headers=%d values=%d",
                    section.label, i, header_len, len(row_data)
                )
                raise ValueError("Header/Data mismatch")

            ws.append(row_data)

    def outfile(self):
        outfile = os.path.join(LWD, self.title + '.xlsx')
        return outfile

    def save(self):
        outfile = self.outfile()
        logger.debug('Saving workbook {}'.format(outfile))
        self.wb.save(outfile)

    def save_report(self):
        outfile = self.outfile()
        logger.debug('Saving report {}'.format(outfile))
        self.wb.save(outfile)
        self.cleanup()
        return outfile

    def cleanup(self):
        self.sections.clear()
        self.styles.clear()

    def column_widths(self, ws, start=1):
        logger.debug('Styling {}...'.format(ws.title))
        logger.debug('Getting Column Widths...')
        col_widths = self.col_widths(ws, start)
        logger.debug('Setting Column Widths...')
        self.set_widths(ws, col_widths)

    def col_widths(self, ws, start):
        col_widths = {}
        for col in ws.iter_cols(min_row=start):
            for cell in col:
                try:
                    cell_width = self.cell_width(cell)
                    col_letter = self.col_letter(cell)
                    widest = col_widths.get(col_letter, 0) < cell_width
                    if widest:
                        col_width = {col_letter: self.col_width(cell_width)}
                        col_widths.update(col_width)
                except Exception:
                    pass
        return col_widths

    def cell_width(self, cell):
        value_str = str(cell.value)
        return (len(value_str) + 2) * 1.1

    def col_letter(self, cell):
        return openpyxl.utils.cell.get_column_letter(cell.col_idx)

    def col_width(self, width):
        return width if width >= 4 else 4

    def set_widths(self, ws, col_widths):
        for col in ws.iter_cols(min_row=1, max_row=1):
            for cell in col:
                try:
                    col_letter = self.col_letter(cell)
                    width = col_widths[col_letter]
                    self.set_width(ws, col_letter, width)
                except Exception:
                    pass

    def set_width(self, ws, letter, width):
        ws.column_dimensions[letter].width = width

    def conceal_columns(self, ws, col_indexes):
        for col_index in col_indexes:
            ws.delete_cols(col_index)


class Section(object):
    @property
    def advanced_style(self):
        return self._advanced_style

    @advanced_style.setter
    def advanced_style(self, value):
        self._advanced_style = value

    @property
    def freezepane(self):
        return self._freezepane

    @freezepane.setter
    def freezepane(self, value):
        self._freezepane = value

    @property
    def first_data_row(self):
        return self._first_data_row

    @first_data_row.setter
    def first_data_row(self, value):
        self._first_data_row = value

    @property
    def number_format_style(self):
        return self._number_format_style

    @number_format_style.setter
    def number_format_style(self, value):
        self._number_format_style = value

    @property
    def concealed_columns(self):
        return self._concealed_columns

    @concealed_columns.setter
    def concealed_columns(self, value):
        self._concealed_columns = value

    @property
    def header_style(self):
        return self._header_style

    @header_style.setter
    def header_style(self, value):
        self._header_style = value

    @property
    def data_style(self):
        return self._data_style

    @data_style.setter
    def data_style(self, value):
        self._data_style = value

    def __init__(self, label, data):
        self.label = label
        self.data = data
        self.advanced_style = AdvancedStyle()
        self.freezepane = 'A2'
        self.first_data_row = 2
        self.number_format_style = '0'
        self.concealed_columns = []

    def has_content(self):
        if len(self.data) > 0:
            logger.info(f'Section {self.label} has {len(self.data)} rows...')
            return True
        return False

    def style(self, cell):
        if cell.row < self.first_data_row:
            cell.style = self.header_style.style.name
        else:
            cell.style = self.data_style.style.name

    def number_format(self, cell):
        if isinstance(cell.value, float):
            float(cell.value)
            cell.value = float(cell.value)
            cell.number_format = '0.00'
        elif isinstance(cell.value, int):
            int(cell.value)
            cell.value = int(cell.value)
            cell.number_format = self.number_format_style
        else:
            try:
                int(cell.value)
                cell.value = int(cell.value)
                cell.number_format = self.number_format_style
            except Exception:
                pass


class Style(object):
    @property
    def start_row(self):
        return self._start_row

    @start_row.setter
    def start_row(self, value):
        self._start_row = value

    def __init__(self, name):
        self.style = openpyxl.styles.NamedStyle(name=name)
        self.label = name
        self.start_row = 1
        self.font()
        self.no_fill()
        self.alignment()

    def font(self, color=DEFAULT_FONT_COLOUR, name=DEFAULT_FONT_NAME,
             size=DEFAULT_FONT_SIZE):
        self.style.font = openpyxl.styles.Font(
            color=color,
            name=name,
            size=size
        )

    def fill(self, style=DEFAULT_FILL_STYLE, color=DEFAULT_FILL_COLOUR):
        self.style.fill = openpyxl.styles.PatternFill(
            style,
            fgColor=color
        )

    def no_fill(self):
        self.style.fill = openpyxl.styles.PatternFill(
            fill_type=None
        )

    def alignment(self, angle=0):
        self.style.alignment = openpyxl.styles.Alignment(
            text_rotation=angle
        )

    def fontsize(self, size):
        self.style.font.size = size


class AdvancedStyle(object):
    def __init__(self):
        pass

    def do(self, ws):
        pass


class TefNokiaLte19(AdvancedStyle):
    VF_FILL = openpyxl.styles.PatternFill("solid", fgColor="FF0000")
    TEF_FILL = openpyxl.styles.PatternFill("solid", fgColor="0075C9")
    ALTERNATE_FILL = openpyxl.styles.PatternFill("solid", fgColor="D9D9D9")
    FONT = openpyxl.styles.Font(size=10, name='Century Gothic')
    CENTRE_ALIGNED = openpyxl.styles.Alignment(
        vertical='center',
        horizontal='center'
    )
    SUB_HEADERS = [
        'PMAX',
        'LCRID',
        'PCI',
        'TAC',
        'EUTRA_CID',
        'MIMO',
        'BW',
        'EARFCN_DL',
        'EARFCN_UL'
    ]

    def __init__(self):
        pass

    def do(self, ws):
        ws.insert_rows(1, amount=2)
        ws.merge_cells('A1:D2')  # Title
        cell = ws['A1']
        cell.font = openpyxl.styles.Font(
            size=16,
            bold=True,
            name='Century Gothic'
        )
        cell.value = 'LTE19 Tx Optimisation Advanced Report'
        cell.alignment = self.CENTRE_ALIGNED

        ws.merge_cells('Q1:T2')  # TEF
        cell = ws['Q1']
        cell.fill = self.TEF_FILL

        ws.merge_cells('U1:X2')  # VF
        cell = ws['U1']
        cell.fill = self.VF_FILL

        ws.merge_cells('AR1:BO2')  # TEF
        cell = ws['AR1']
        cell.fill = self.TEF_FILL

        ws.merge_cells('BP1:CU2')  # VF
        cell = ws['BP1']
        cell.fill = self.VF_FILL

        ws.merge_cells('FF1:PQ1')  # TEF
        cell = ws['FF1']
        cell.fill = self.TEF_FILL

        ws.merge_cells('PR1:UV1')  # VF
        cell = ws['PR1']
        cell.fill = self.VF_FILL

        bands = {
            'L800': range(1, 7),
            'L900': range(1, 7),
            'L1800': range(1, 7),
            'L2100': range(1, 7),
            'C1_L2300TDD': range(1, 4),
            'C2_L2300TDD': range(1, 4)
        }

        self.sub_headers(ws, bands, 164)

        bands = {
            'L800': range(1, 7),
            'L1800': range(1, 4),
            'L2100': range(1, 4),
            'L2600': range(1, 4)
        }

        self.sub_headers(ws, bands, 434)

    def sub_headers(self, ws, bands, column_index):
        alternate_fill = True
        for band in bands:
            for sector in bands[band]:
                label = 'S{}_{}'.format(sector, band)
                end = column_index + 8
                ws.merge_cells(
                    start_row=2,
                    start_column=column_index,
                    end_row=2,
                    end_column=end
                )
                cell = ws.cell(2, column_index)
                cell.value = label
                cell.font = self.FONT
                cell.alignment = self.CENTRE_ALIGNED
                for h in range(0, 9):
                    header = ws.cell(3, column_index + h)
                    header.value = self.SUB_HEADERS[h]
                if alternate_fill:
                    cell.fill = self.ALTERNATE_FILL
                    for col in ws.iter_cols(
                        min_col=column_index,
                        max_col=end,
                        min_row=4,
                        max_row=ws.max_row
                    ):
                        for cell in col:
                            cell.fill = self.ALTERNATE_FILL
                alternate_fill = not alternate_fill
                column_index += 9


class TefNokiaNR19(AdvancedStyle):
    VF_FILL = openpyxl.styles.PatternFill("solid", fgColor="FF0000")
    TEF_FILL = openpyxl.styles.PatternFill("solid", fgColor="0075C9")
    ALTERNATE_FILL = openpyxl.styles.PatternFill("solid", fgColor="D9D9D9")
    HEADER_FILL = openpyxl.styles.PatternFill("solid",
                                              fgColor=GENESIS_PRIMARY_COLOUR)
    FONT = openpyxl.styles.Font(size=10, name='Century Gothic', color=WHITE)
    HEADER_FONT = openpyxl.styles.Font(size=10, name='Century Gothic',
                                       color=WHITE)
    CENTRE_ALIGNED = openpyxl.styles.Alignment(
        vertical='center',
        horizontal='center'
    )
    SUB_HEADERS = [
        'eTAC',
        'administrativeState',
        'operationalState',
        'cellBarred',
        'dlMimoMode',
        'mMimoAntArrayMode',
        'actBeamforming',
        'chBw',
        'pMax',
        'nrarfcn',
        'freqBandIndicatorNR',
        'physCellId'
    ]

    def __init__(self):
        pass

    def do(self, ws):
        ws.insert_rows(1, amount=1)
        ws.merge_cells('A1:B1')  # Title
        cell = ws['A1']
        cell.font = openpyxl.styles.Font(
            size=12,
            bold=True,
            name='Century Gothic'
        )
        cell.value = 'NR19 Tx Optimisation Advanced Report'
        cell.alignment = self.CENTRE_ALIGNED

        bands = {
            'TEF NR3400': range(1, 7),
            'TEF NR700': range(1, 4),
            'TEF NR2100': range(1, 4),
            'VF NR3400': range(1, 4)
        }

        self.sub_headers(ws, bands, 94)

    def sub_headers(self, ws, bands, column_index):
        alternate_fill = True
        for band in bands:
            for sector in bands[band]:
                label = '{}_S{}'.format(band, sector)
                end = column_index + len(self.SUB_HEADERS) - 1
                ws.merge_cells(
                    start_row=1,
                    start_column=column_index,
                    end_row=1,
                    end_column=end
                )
                cell = ws.cell(1, column_index)
                cell.value = label
                cell.font = self.FONT
                cell.alignment = self.CENTRE_ALIGNED

                if column_index < 93 + (len(self.SUB_HEADERS) * 12):
                    cell.fill = self.TEF_FILL
                else:
                    cell.fill = self.VF_FILL

                for h in range(0, len(self.SUB_HEADERS)):
                    header = ws.cell(2, column_index + h)
                    header.value = self.SUB_HEADERS[h]
                    header.fill = self.HEADER_FILL
                    header.font = self.HEADER_FONT

                if alternate_fill:
                    # cell.fill = self.ALTERNATE_FILL
                    for col in ws.iter_cols(
                        min_col=column_index,
                        max_col=end,
                        min_row=3,
                        max_row=ws.max_row
                    ):
                        for cell in col:
                            cell.fill = self.ALTERNATE_FILL
                alternate_fill = not alternate_fill
                column_index += len(self.SUB_HEADERS)
