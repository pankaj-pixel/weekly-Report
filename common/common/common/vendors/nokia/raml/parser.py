import copy
import logging
from xml.etree import ElementTree

import common.utils.filter as filter
from common.utils.format import pretty_sorted_json

logger = logging.getLogger('app')

RAML20_XSD = 'raml20.xsd'
RAML21_XSD = 'raml21.xsd'

RAML20_NS = '{' + RAML20_XSD + '}'
RAML21_NS = '{' + RAML21_XSD + '}'

RAML20_VERSION = '2.0'
RAML21_VERSION = '2.1'

RAML_TAG = 'raml'
HEADER_TAG = 'header'
LOG_TAG = 'log'
CMDATA_TAG = 'cmData'
MO_TAG = 'managedObject'
PARAMETER_TAG = 'p'
LIST_TAG = 'list'
ITEM_TAG = 'item'
DEFAULTS_TAG = 'defaults'

DN_ATTR = 'distName'
TEMPLATE_DN = 'dn'
MOC_ATTR = 'class'
VERSION_ATTR = 'version'
NAME_ATTR = 'name'
XMLNS_ATTR = 'xmlns'
PLAN_ATTR = 'plan'
CREATED_ATTR = 'created'
SCOPE_ATTR = 'scope'

SCOPE_VAL_ALL = 'all'


class Parser(object):
    def __init__(
        self,
        filename,
        format=20,
        classfilter=filter.Filter(),
        mofilter=filter.Filter(),
        versionfilter=filter.Filter(),
        adaptationfilter=filter.Filter(),
        namefilter=filter.Filter(),
        parameterfilter=filter.Filter(),
        valuefilter=filter.Filter(),
        callback=(lambda x, y: True),
        batchsize=500,
        includemowithnopars=True
    ):
        self.filename = filename
        self.classfilter = classfilter
        self.mofilter = mofilter
        self.versionfilter = versionfilter
        self.adaptationfilter = adaptationfilter
        self.namefilter = namefilter
        self.parameterfilter = parameterfilter
        self.valuefilter = valuefilter
        if format == 20:
            self.ns = RAML20_NS
        elif format == 21:
            self.ns = RAML21_NS
        self.motag = self.ns + MO_TAG
        self.callback = callback
        self.batchsize = batchsize
        self.includemowithnopars = includemowithnopars
        self.output = None
        self._log_filter_setup()

    def parse(self):
        batched_elements = []
        total = 0
        processed = 0

        context = ElementTree.iterparse(
            self.filename, events=('start', 'end'))
        _, root = next(context)
        cm_data = root.find('./{}{}'.format(self.ns, 'cmData'))

        for event, element in context:
            if element.tag == self.motag and event == 'end':
                if self.process_mo(element):
                    batched_elements.append(copy.deepcopy(element))
                    processed += 1

                if self.process_batch(batched_elements):
                    self.callback(self.filename, batched_elements)
                    batched_elements.clear()

                element.clear()
                total += 1

                if cm_data is not None:
                    cm_data.remove(element)

        if self.process_final_batch(batched_elements):
            self.callback(self.filename, batched_elements)

        return total, processed

    def process_mo(self, element):
        result = (
            self.allowed_by_filter(element) and
            (
                self.non_empty_element(element) or
                self.element_with_attr(element)
            )
        )
        return result

    def process_batch(self, batched_elements):
        return (
            len(batched_elements) == self.batchsize and
            self.batchsize != -1
        )

    def process_final_batch(self, batched_elements):
        return len(batched_elements) > 0

    def non_empty_element(self, element):
        return len(element) > 0

    def element_with_attr(self, element):
        return len(element.attrib) > 0 and self.includemowithnopars

    def allowed_by_filter(self, element):
        return (
            self.filter_class(element) and
            self.filter_mo(element) and
            self.filter_version(element) and
            self.filter_adaptation(element) and
            self.filter_name(element)
        )

    def filter_class(self, element):
        if MOC_ATTR in element.attrib:
            return self.classfilter.filter(element.attrib[MOC_ATTR])
        else:
            return True

    def filter_mo(self, element):
        if DN_ATTR in element.attrib:
            return self.mofilter.filter(element.attrib[DN_ATTR])
        else:
            return True

    def filter_version(self, element):
        if VERSION_ATTR in element.attrib:
            return self.versionfilter.filter(element.attrib[VERSION_ATTR])
        else:
            return True

    def filter_adaptation(self, element):
        if MOC_ATTR in element.attrib:
            return self.adaptationfilter.filter(element.attrib[MOC_ATTR])
        else:
            return True

    def filter_name(self, element):
        if NAME_ATTR in element.attrib:
            return self.namefilter.filter(element.attrib[NAME_ATTR])
        else:
            return True

    def insert_mos_to_db(self, managed_objects):
        pass

    def to_csv_file(self, output_folder):
        pass

    def to_db_as_json(self, dbh):
        pass

    def _log_filter_setup(self):
        filters = {
            'MOC': self.classfilter,
            'MO': self.mofilter,
            'VERSION': self.versionfilter,
            'ADAPTATION': self.adaptationfilter,
            'NAME': self.namefilter,
            'PAR': self.parameterfilter,
            'VALUE': self.valuefilter,

        }

        for label, filter_def in filters.items():
            if len(filter_def.include) > 0 or len(filter_def.exclude) > 0:
                logger.info('{} filter: include={}, exclude={}'.format(
                    label, filter_def.include, filter_def.exclude))


def content_summary(filename, **kwargs):
    def callback(filename, batch):
        for element in batch:
            summary['total'] += 1
            class_abbr = element.attrib[MOC_ATTR]
            if 'version' in element.attrib:
                version = element.attrib[VERSION_ATTR]
                summary['versions'].add(version)

            if 'name' in element.attrib:
                name = element.attrib[NAME_ATTR]
                summary['names'].add(name)

            if 'distName' in element.attrib:
                name = element.attrib[DN_ATTR]
                summary['dns'].add(name)

            if class_abbr in summary:
                class_count = summary['mocs'][class_abbr]
                class_count += 1
                summary['mocs'][class_abbr] = class_count
            else:
                summary['mocs'][class_abbr] = 1

            # summary['mocs'] = len(summary) - 1

    summary = {
        'total': 0,
        'versions': set(),
        'names': set(),
        'dns': set(),
        'mocs': {}
    }
    parser = Parser(filename, callback=callback, **kwargs)
    parser.parse()
    count = summary['total']
    summary['versions'] = list(summary['versions'])
    summary['names'] = list(summary['names'])
    logger.debug(pretty_sorted_json(sorted(list(summary['dns']))))
    logger.debug(pretty_sorted_json(summary))
    logger.debug(f'File contains {count} ManagedObjects')
    moc_count = summary['mocs']
    logger.debug(f'File contains {moc_count} Managed Object Classes')
