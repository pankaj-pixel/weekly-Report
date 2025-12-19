import re
from xml.etree.ElementTree import Element

import common.utils.format as format
import common.utils.validation as validation
import common.vendors.nokia.raml.markup as markup
import common.vendors.nokia.raml.parameter as parameter
from common.vendors.nokia.raml.defaults import Defaults


class ManagedObject(Element):
    @property
    def fqclass(self):
        fragments = [
            fragment for fragment in [self.adaptation, self.class_abbr]
            if fragment is not None
        ]
        return ':'.join(fragments)

    def __init__(self, element_or_dn, class_abbr=None, version=None,
                 adaptation=None, fq_class=None, template_name=None):

        if isinstance(element_or_dn, Element):
            super().__init__(element_or_dn.tag, attrib=element_or_dn.attrib)
            super().extend(element_or_dn)
            self.dn = self.attrib.get(markup.DN_ATTR, None)
            if self.dn is None:
                self.dn = self.attrib.get(markup.NAME_ATTR, None)
            self.version = self.attrib.get(markup.VERSION_ATTR, None)
        elif isinstance(element_or_dn, str):
            self.dn = element_or_dn
            self.tag = markup.MO_TAG

        self.rdn = self.dn.split('/')[-1]
        self.class_abbr = self._class_abbr(class_abbr)
        self.instance = self._instance_from_dn(self.dn)
        if adaptation is None:
            self.adaptation = self._adaptation(self.class_abbr)
        else:
            self.adaptation = adaptation

        if isinstance(element_or_dn, str):
            self.version = version
            self.attrib[markup.DN_ATTR] = self.dn
            self.attrib[markup.MOC_ATTR] = self.class_abbr
            self.attrib[markup.VERSION_ATTR] = self.version
            self.attrib[markup.MOC_ATTR] = self.fqclass

        if template_name is not None:
            self._add_template(template_name)

    def update_dn(self, dn):
        self.dn = dn
        self.instance = self._instance_from_dn(self.dn)
        self.attrib[markup.DN_ATTR] = self.dn

    def _class_abbr(self, moc):
        if self.attrib.get(markup.MOC_ATTR, None) is not None:
            fqclass = self.attrib[markup.MOC_ATTR]
            return self._moc_from_fqclass(fqclass)

        if moc is None:
            return self._moc_from_dn(self.dn)

        return self._moc_from_fqclass(moc)

    def _moc_from_fqclass(self, fqclass):
        if ':' in fqclass and fqclass.count(':') == 1:
            adaptation, moc = fqclass.split(':')
            return moc

        if ':' in fqclass and fqclass.count(':') == 2:
            adaptation, moc = ':'.join(fqclass.split(
                ':')[:-1]), fqclass.split(':')[-1]
            return moc
        return fqclass

    def _adaptation(self, moc):
        if self.attrib.get(markup.MOC_ATTR, None) is not None:
            fqclass = self.attrib[markup.MOC_ATTR]
            return self._adaptation_from_fqclass(fqclass)

        if moc is None:
            return None

        return self._adaptation_from_fqclass(moc)

    def _adaptation_from_fqclass(self, fqclass):
        if ':' in fqclass and fqclass.count(':') == 1:
            adaptation, moc = fqclass.split(':')
            return adaptation

        if ':' in fqclass and fqclass.count(':') == 2:
            adaptation, moc = ':'.join(fqclass.split(
                ':')[:-1]), fqclass.split(':')[-1]
            return adaptation
        return None

    def _moc_from_dn(self, dn):
        dn_fragments = dn.split('/')
        mo_instance = dn_fragments[-1]
        instance_fragments = mo_instance.split('-')
        moc = instance_fragments[0]
        return moc

    def _instance_from_dn(self, dn):
        dn_fragments = dn.split('/')
        mo_instance = dn_fragments[-1]
        instance_fragments = mo_instance.split('-')
        instance = '-'.join(instance_fragments[1:])
        return instance

    def add_parameter(self, abbr_name, value):
        if not self.excluded(abbr_name) and value is not None:
            p = self.find("./*[@{}='{}']".format(markup.NAME_ATTR, abbr_name))
            if p is None:
                new_p = parameter.p_by_name_value(abbr_name, value)
            else:
                self.remove(p)
                new_p = parameter.p_by_element(abbr_name, value, p)
                new_p.update_value(value)
            self.append(new_p)
        return abbr_name, value

    def add_parameters(self, parameters):
        for abbr_name, value in parameters.items():
            self.add_parameter(abbr_name, value)

    def add_defaults(self, template_name):
        defaults = self.find(".//{}defaults".format(markup.RAML20_NS))
        if defaults is None:
            defaults = self.find(".//defaults")

        if defaults is None:
            defaults = Defaults(template_name)
            self.append(defaults)
        else:
            defaults.attrib[markup.NAME_ATTR] = template_name
        return template_name

    def excluded(self, abbr_name):
        return False

    def as_json(self):
        obj = self.as_dict()
        return format.pretty_sorted_json(obj)

    def as_dict(self):
        obj = {
            'dn': self.dn,
            'class': self.class_abbr,
            'version': self.version,
            'template': self._template(self),
            'parameters': {},
            'adaptation': self.adaptation,
            'fqclass': self.fqclass,
            'instance': self.instance,
            'rdn': self.rdn
        }

        tagid = self._namespace() + markup.PARAMETER_TAG
        elements = [element for element in self if element.tag == tagid]
        simple_parameters = self._simple_parameters_dict(elements)
        obj['parameters'].update(simple_parameters)

        tagid = self._namespace() + markup.LIST_TAG
        elements = [element for element in self if element.tag == tagid]
        structured_parameters = self._structured_parameters_dict(elements)
        obj['parameters'].update(structured_parameters)

        return obj

    def _simple_parameters_dict(self, elements):
        result = {}
        for element in elements:
            if markup.NAME_ATTR in element.attrib:
                name = element.attrib[markup.NAME_ATTR]
                value = element.text
                value = validation.typed(value)
                result.update({name: value})
            else:
                value = element.text
                result.update({value: 'scalar_list'})

        values = [value for value in result.values() if value != 'scalar_list']
        if len(values) == 0 and len(elements) > 0:
            return list(result.keys())
        return result

    def _structured_parameters_dict(self, elements):
        result = {}
        for element in elements:
            if markup.NAME_ATTR in element.attrib:
                name = element.attrib[markup.NAME_ATTR]
                tagid = self._namespace() + markup.ITEM_TAG
                list_items = [item for item in element if item.tag == tagid]

                tagid = self._namespace() + markup.PARAMETER_TAG
                p_items = [item for item in element if item.tag == tagid]

                if len(list_items) > 0 and len(p_items) == 0:
                    items_dict = self._items_dict(list_items)
                    result.update({name: items_dict})

                if len(p_items) > 0 and len(list_items) == 0:
                    pars = self._simple_parameters_dict(p_items)
                    result.update({name: pars})

        return result

    def _items_dict(self, elements):
        result = {}
        for index, list_item in enumerate(elements):
            if markup.NAME_ATTR in list_item.attrib:
                key = list_item.attrib[markup.NAME_ATTR]
            else:
                key = str(index)
                pars = self._simple_parameters_dict(list_item)

                result.update({key: pars})
        return result

    def _template(self, element):
        ns = self._namespace()
        template = element.find(ns + markup.DEFAULTS_TAG)
        if template is None:
            return ''
        return template.attrib[markup.NAME_ATTR]

    def _namespace(self):
        match = re.match(r'^({.+})', self.tag)
        if match:
            return match.group(1)

        return ''

    def _add_template(self, template_name):
        default = Defaults(template_name)
        self.append(default)
