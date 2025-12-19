import logging
import os
import re

from common.database.models.core import info_schema_field_definitions

logger = logging.getLogger()


class UMLFile:
    OPTIONS = [
        'skinparam defaultFontName Century Gothic',
        'skinparam style strictuml',
        'skinparam linetype ortho'
    ]

    def __init__(self, filename, title="UML Diagram"):
        self.filename = filename
        self.title = title

    def save(self, content):
        with open(self.filename, 'w') as fh:
            fh.write(f'@startuml {self.title}\n\n')

            for option in self.OPTIONS:
                fh.write(f'{option}\n')

            fh.write('\n\n')

            for obj in content:
                fh.write(obj.write())

            fh.write('\n\n@enduml')


class UMLObject:
    def __init__(self, id='object', label='obj', alias=None, shape='frame'):
        self.id = id
        self.label = label
        self.alias = alias
        self.shape = shape
        self.content = []

    def write(self):
        if self.alias is not None:
            return f'{self.id} "{self.label}" as "{self.alias}"'
        return f'{self.id} "{self.label}"'


class UMLContainer(UMLObject):
    def __init__(self, label, shape='frame'):
        self.label = label
        self.content = []
        self.shape = shape

    def add_content(self, obj):
        self.content.append(obj)

    def write(self):
        output = [f'{self.shape} "{self.label}" {{']

        for obj in self.content:
            output.append(obj.write())

        output.append('}\n')

        return '\n'.join(output)


class UMLText:
    def __init__(self, text):
        self.text = text

    def write(self):
        return f'{self.text}'


class UMLCLass(UMLObject):
    def __init__(self, id='class', label='obj', alias=None, shape='class', inherits=None):
        super().__init__(id, label, alias, shape)
        self.inherits = inherits

    def write(self):
        if self.inherits is not None:
            output = [f'{self.shape} "{self.label}" <<{self.inherits}>> {{']
        else:
            output = [f'{self.shape} "{self.label}" {{']

        for obj in self.content:
            output.append(obj.write())

        output.append('}\n')

        return '\n'.join(output)


def db_schema_uml(target_schema):
    data = info_schema_field_definitions()
    data_by_table = {}
    for row in data:
        table = '.'.join([row.schema_name, row.table_name])
        if table in data_by_table:
            data_by_table[table].append(row)
        else:
            data_by_table[table] = [row]

    uml_file = UMLFile(
        filename='/tmp/db_diagram.puml', title=f'{target_schema} Schema')
    schema = UMLContainer(label=target_schema, shape='frame')

    for table, table_data in data_by_table.items():
        schema_name, table_name = table.split('.')
        if schema_name == target_schema:
            label = f'{table_name} [{table_data[0].table_type}]'
            container = UMLContainer(label=label, shape='entity')
            last_item = table_data[-1]
            for item in table_data:
                text = (
                    f'{item.column}: <{item.data_type}> '
                    f'{"default " + str(item.default) if item.default else ""} '
                    f'{"NOT NULL" if item.nullable == "NO" else ""}'
                )
                uml_obj = UMLText(text)
                container.add_content(uml_obj)

                if item != last_item:
                    uml_obj = UMLText('--')
                    container.add_content(uml_obj)

            schema.add_content(container)

    uml_file.save([schema])


def class_uml(target_module):

    class_def_regexp = r'(?:^|\s+)class\s+([A-Za-z0-9_]+)(:|\([A-Za-z0-9_]+\))'

    target_path = target_module.replace('.', os.path.sep)

    uml_file = UMLFile(
        filename='/tmp/db_diagram.puml', title=f'{target_module} UML')

    path_match = re.match(r'(.+/backend/src)', __file__)
    if path_match:
        root_path = os.path.join(path_match.group(1), target_path)

        package = UMLContainer(label=target_module, shape='package')

        for root, folders, files in os.walk(root_path):
            for _file in files:
                _, ext = os.path.splitext(_file)
                filename = os.path.join(root, _file)
                if ext == '.py':
                    with open(filename, 'r') as fh:
                        content = fh.readlines()

                        class_defs = [
                            line for line in content
                            if re.search(class_def_regexp, line)
                        ]

                        for class_def in class_defs:
                            class_match = re.match(class_def_regexp, class_def)
                            if class_match:
                                class_name = class_match.group(1)
                                parent = class_match.group(2)
                                parent = parent if '(' in parent else None

                                if parent is not None:
                                    parent = parent.replace(
                                        '(', '').replace(')', '')

                                uml_class = UMLCLass(
                                    label=class_name, inherits=parent
                                )

                                package.add_content(uml_class)

        uml_file.save([package])
