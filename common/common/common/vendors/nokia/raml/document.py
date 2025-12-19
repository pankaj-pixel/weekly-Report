import logging
from datetime import datetime
from xml.etree import ElementTree as ET
from xml.etree.ElementTree import Element

import common.vendors.nokia.raml.markup as markup

logger = logging.getLogger()


class Document(Element):
    def __init__(self, version=20, gsm=False):
        self.tag = markup.RAML_TAG
        self.gsm = gsm
        if version == 21:
            self.attrib[markup.VERSION_ATTR] = markup.RAML21_VERSION
            self.attrib[markup.XMLNS_ATTR] = markup.RAML21_XSD
        else:
            self.attrib[markup.VERSION_ATTR] = markup.RAML20_VERSION
            self.attrib[markup.XMLNS_ATTR] = markup.RAML20_XSD
        self.append(self.cmdata())

    def cmdata(self):
        cm_data = Element(markup.CMDATA_TAG, type=markup.PLAN_ATTR)
        if self.gsm is False:
            cm_data.append(self.header())
        else:
            cm_data.attrib[markup.SCOPE_ATTR] = markup.SCOPE_VAL_ALL
        return cm_data

    def header(self):
        header = Element(markup.HEADER_TAG)
        log = self._log()
        header.append(log)
        return header

    def gsm_header(self):
        header = Element(markup.HEADER_TAG)
        now = self._timestamp()
        log = Element(markup.LOG_TAG, dateTime=now, action=markup.CREATED_ATTR,
                      appInfo='67656E657369732D746F6F6C6B6974')
        # 67656E657369732D746F6F6C6B6974 is HEX
        # representation of 'genesis-toolkit'
        log.text = 'Internal values are used.'
        header.append(log)
        return header

    def _timestamp(self):
        now = datetime.now()
        return now.isoformat(sep='T', timespec='milliseconds')

    def _log(self):
        attrs = {
            'dateTime': self._timestamp(),
            'action': markup.CREATED_ATTR,
            'appInfo': self._app_info()
        }
        log = Element(markup.LOG_TAG, **attrs)
        log.text = 'Internal values are used.'
        return log

    def _app_info(self):
        # 67656E657369732D746F6F6C6B6974 is HEX of 'genesis-toolkit'
        return '67656E657369732D746F6F6C6B6974'

    def add_managed_object(self, mo):
        cm_data = self.find(markup.CMDATA_TAG)
        cm_data.append(mo)
        return True

    def validate(self):
        pass


def build_raml20(managed_objects):
    content = build_raml(managed_objects, raml=20)
    return content


def build_raml21(managed_objects):
    content = build_raml(managed_objects, raml=21)
    return content


def build_raml21_gsm(managed_objects):
    content = build_raml(managed_objects, raml=21, gsm=True)
    return content


def build_raml(managed_objects, raml=21, gsm=False):
    scf = Document(raml, gsm)
    for mo in managed_objects:
        scf.add_managed_object(mo)
    return scf


def write_xml(content, outfile):
    xml_doc = ET.ElementTree(content)
    xml_doc.write(outfile,
                  encoding='UTF-8',
                  xml_declaration=True,
                  short_empty_elements=True)


class RAML20Output:
    def write(self, managed_objects, outfile):
        logger.info(f'Writing output to {outfile}')
        content = build_raml20(managed_objects)
        write_xml(content, outfile)

        return [outfile]


class RAML21Output:
    def write(self, managed_objects, outfile):
        logger.info(f'Writing output to {outfile}')
        content = build_raml21(managed_objects)
        write_xml(content, outfile)

        return [outfile]


class RAML21GsmOutput:
    def write(self, managed_objects, outfile):
        logger.info(f'Writing output to {outfile}')
        content = build_raml21_gsm(managed_objects)
        write_xml(content, outfile)

        return [outfile]
