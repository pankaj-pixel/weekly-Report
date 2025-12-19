from xml.etree.ElementTree import Element

import common.utils.format as format
import common.vendors.nokia.raml.markup as markup
from common.utils.validation import validate


def p_type(value):
    if isinstance(value, str) or isinstance(value, int):
        return SimpleP
    elif isinstance(value, list):
        return ListP
    elif isinstance(value, dict):
        return StructuredP
    else:
        return SimpleP


def p_by_name_value(name, value):
    PClass = p_type(value)
    new_p = PClass(name, value)
    return new_p


def p_by_element(name, value, element):
    PClass = p_type(value)
    new_p = PClass(None, None, element=element)
    return new_p


class Parameter(Element):
    def __init__(self, abbr_name, value, element=None):
        self.tag = self._tag()
        self.abbr_name = abbr_name
        if abbr_name is not None:
            self.attrib[markup.NAME_ATTR] = self.abbr_name
        if value is not None:
            self.update_value(value)
        if element is not None:
            super().__init__(element.tag, attrib=element.attrib)
            super().extend(element)
            self.abbr_name = self.attrib[markup.NAME_ATTR]

    def _tag(self):
        return markup.PARAMETER_TAG

    def update_value(self, value):
        if value is None:
            value = ''

        self.text = value
        self.value = value
        return self.text

    def as_json(self):
        obj = self.as_dict()
        return format.pretty_sorted_json(obj)

    def as_dict(self):
        return {
            self.abbr_name: self.value
        }

    def _clear(self):
        items = [item for item in self]
        for item in items:
            self.remove(item)
        return True


class SimpleP(Parameter):
    def __init__(self, abbr_name, value, element=None):
        super().__init__(abbr_name, value, element)
        if element is not None:
            self.value = element.text
            self.text = element.text

    def _tag(self):
        return markup.PARAMETER_TAG

    def update_value(self, value):
        validatedvalue = validate(value)
        self.text = validatedvalue
        self.value = validatedvalue
        return validatedvalue


class StructuredP(Parameter):
    def __init__(self, abbr_name, value, element=None):
        super().__init__(abbr_name, value, element)

    def _tag(self):
        return markup.LIST_TAG

    def update_value(self, value):
        if isinstance(value, dict):
            self.value = value
            self._clear()
            for item, parameters in value.items():
                try:
                    int(item)
                    item_element = Element(markup.ITEM_TAG)
                    item_element = self._update_item_values(
                        item_element, parameters)
                    self.append(item_element)
                except ValueError:
                    item_element = self.find(
                        "./{}[@{}='{}']".format(
                            markup.ITEM_TAG, markup.NAME_ATTR, item))
                    if item_element is None:
                        item_element = Element(markup.ITEM_TAG, name=item)
                        item_element = self._update_item_values(
                            item_element, parameters)
                        self.append(item_element)
        else:
            pass

        return self

    def _update_item_values(self, item_element, parameters):
        for parameter, value in parameters.items():
            p_element = item_element.find(
                "./{}[@{}='{}']".format(
                    markup.PARAMETER_TAG, markup.NAME_ATTR, parameter))
            if value is not None:
                if p_element is None:
                    new_p = SimpleP(parameter, value)
                    item_element.append(new_p)
                else:
                    new_p = SimpleP(None, None, element=p_element)
                    new_p.update_value(value)
                    item_element.remove(p_element)
        return item_element


class ListP(Parameter):
    def __init__(self, abbr_name, value, element=None):
        super().__init__(abbr_name, value, element)

    def _tag(self):
        return markup.LIST_TAG

    def update_value(self, values):
        if isinstance(values, list):
            self.value = values
            self._clear()
            for value in values:
                if value is not None:
                    simple_p = SimpleP(None, value)
                    self.append(simple_p)
        else:
            pass
        return values
