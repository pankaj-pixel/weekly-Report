class HTMLSiteDataDocument:
    HTML_STYLE = '''
    /* latin-ext */
    @font-face {
    font-family: 'Muli';
    font-style: normal;
    font-weight: 400;
    src: local('Muli Regular'),
    local('Muli-Regular'),
    url(https://fonts.gstatic.com/s/muli/v12/7Auwp_0qiz-afTzGLRrX.woff2)
    format('woff2');
    unicode-range: U+0100-024F, U+0259, U+1E00-1EFF, U+2020, U+20A0-20AB,
    U+20AD-20CF, U+2113, U+2C60-2C7F, U+A720-A7FF;
    }

    /* latin */
    @font-face {
    font-family: 'Muli';
    font-style: normal;
    font-weight: 400;
    src: local('Muli Regular'),
    local('Muli-Regular'),
    url(https://fonts.gstatic.com/s/muli/v12/7Auwp_0qiz-afTLGLQ.woff2)
    format('woff2');
    unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6,
    U+02DA, U+02DC, U+2000-206F, U+2074, U+20AC, U+2122, U+2191, U+2193,
    U+2212, U+2215, U+FEFF, U+FFFD;
    }

    * {
        font-family: 'Muli';
        color: rgb(87, 86, 86);
    }


    table {
        border: 1px solid black;
        border-collapse: collapse;
        margin-bottom: 40px;
    }


    tr, td, th {
        border: 1px solid black;
        border-collapse: collapse;
    }

    tr, td, th{
        padding-top: 2px;
        padding-bottom: 2px;
        padding-left: 4px;
        padding-right: 4px;
    }

    th {
        color: white;
        background: rgb(62, 184, 199);
    }

    .span-th {
        color: rgb(87, 86, 86);
        background: none;
        text-align: left;
    }

    tr:hover td {
        background: rgb(62, 184, 199);
        color: white;
    }

    tr:nth-of-type(even) {
      background-color:rgb(230, 230, 230);
    }
    '''

    def __init__(self, id, tables):
        self.id = id
        self.tables = tables

    def _document(self):
        html = []
        html.append('<style>')
        html.append(self.HTML_STYLE)
        html.append('</style>')
        html.append('<h1>')
        html.append('{} Test Call Data'.format(self.id))
        html.append('</h1>')
        tables = self._tables()
        html.extend(tables)
        return html

    def _tables(self):
        html = []
        for table in self.tables:
            html.extend(table)
        return html

    def html(self):
        return self._document()


class HTMLSiteDataGrid:
    def __init__(self, title, headers, data):
        self.title = title
        self.data = data
        self.headers = headers
        self.span = len(self.headers)

    def _table(self):
        html = []
        html.append('<table>')
        title = self._title()
        html.extend(title)
        headers = self._table_headers()
        html.extend(headers)
        rows = self._table_rows()
        html.extend(rows)
        html.append('</table>')
        return html

    def _title(self):
        html = []
        html.append('<tr>')
        html.append('<th class="span-th" colspan="{}">'.format(self.span))
        html.append('{} Test Call details:'.format(self.title))
        html.append('</th>')
        html.append('</tr>')
        return html

    def _table_headers(self):
        html = []
        html.append('<tr>')
        th_list = ['<th>{}</th>'.format(header) for header in self.headers]
        html.extend(th_list)
        html.append('</tr>')
        return html

    def _table_rows(self):
        html = []
        td_list = [self._table_row(row) for row in self.data]
        for row in td_list:
            html.extend(row)
        return html

    def _table_row(self, row):
        html = []
        html.append('<tr>')
        td_list = [
            '<td>{}</td>'.format(row[header]) for header in self.headers
        ]
        html.extend(td_list)
        html.append('</tr>')
        return html

    def grid(self):
        return self._table()
