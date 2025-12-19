from common.database.models.configuration import ToolkitParameterTable


def parameter_value(name):
    table = ToolkitParameterTable()
    rows = table.select(binds={'name': name}, where_fields=['name'])
    if len(rows) == 1:
        row = rows.pop()
        return row.value
    return None
