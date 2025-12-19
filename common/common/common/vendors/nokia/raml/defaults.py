from xml.etree.ElementTree import Element

import common.vendors.nokia.raml.markup as markup
from common.utils.format import pretty_sorted_json


class Defaults(Element):
    def __init__(self, name_or_element):
        if isinstance(name_or_element, Element):
            element = name_or_element
            super().__init__(element.tag, attrib=element.attrib)
            super().extend(element)
            self.name = self.attrib.get(markup.NAME_ATTR, None)
        elif isinstance(name_or_element, str):
            template_name = name_or_element
            self.name = template_name
            self.attrib[markup.NAME_ATTR] = self.name
            self.tag = markup.DEFAULTS_TAG

    def change_value(self, template_name):
        self.name = template_name
        self.attrib[markup.NAME_ATTR] = self.name

    def as_json(self):
        obj = self.as_dict()
        return pretty_sorted_json(obj)

    def as_dict(self):
        obj = {
            self.tag: self.name
        }
        return obj
