import copy
import json

import common.utils.filter as filter
import common.vendors.nokia.raml.markup as markup
from common.utils.format import pretty_sorted_json
from common.vendors.nokia.raml.mo import ActualMo
from factory import op_log as logging
from lxml import etree


class Parse(object):
    def __init__(self, filename, format=20,
                        classfilter=filter.Filter(),
                        mofilter=filter.Filter(),
                        versionfilter=filter.Filter(),
                        adaptationfilter=filter.Filter(),
                        namefilter=filter.Filter(),
                        parameterfilter=filter.Filter(),
                        valuefilter=filter.Filter(),
                        outfunction=(lambda x: True),
                        batchsize=500):
        self.filename = filename
        self.classfilter = classfilter
        self.mofilter = mofilter
        self.versionfilter = versionfilter
        self.adaptationfilter = adaptationfilter
        self.namefilter = namefilter
        self.parameterfilter = parameterfilter
        self.valuefilter = valuefilter
        if format == 20:
            self.ns = markup.RAML20_NS
        elif format == 21:
            self.ns = markup.RAML21_NS
        self.motag = self.ns + markup.MO_TAG
        self.mocount = self.count_mos_in_file()
        self.outfunction = outfunction
        self.batchsize = batchsize


    def parse_raml(self):
        logging.debug('Fetching {} of {} Managed Objects...'.format(self.mocount[1], self.mocount[0]))
        logging.debug('Filters:')
        logging.debug('\tMOC: include={}, exclude={}'.format(self.classfilter.include, self.classfilter.exclude))
        logging.debug('\tMO: include={}, exclude={}'.format(self.mofilter.include, self.mofilter.exclude))
        logging.debug('\tVERSION: include={}, exclude={}'.format(self.versionfilter.include, self.versionfilter.exclude))
        logging.debug('\tADAPTATION: include={}, exclude={}'.format(self.adaptationfilter.include, self.adaptationfilter.exclude))
        logging.debug('\tNAME: include={}, exclude={}'.format(self.namefilter.include, self.namefilter.exclude))
        logging.debug('\tPAR: include={}, exclude={}'.format(self.parameterfilter.include, self.parameterfilter.exclude))
        logging.debug('\tVALUE: include={}, exclude={}'.format(self.valuefilter.include, self.valuefilter.exclude))
        managed_objects = []
        class_summary = {}
        for event, element in etree.iterparse(self.filename,
                                              tag=self.motag):
            class_summary.update({mo.element.attrib['class'] : 0})
            if self.fetch_mo(element):
                mo = ActualMo(element, self.ns)
                mo.filter_pars(self.parameterfilter, self.valuefilter)
                if len(mo.element) > 0 or len(mo.element.attrib) > 0:
                    json = mo.json_template()
                    managed_objects.append(copy.deepcopy(json))
            if len(managed_objects) >= self.batchsize and self.batchsize != -1:
                self.outfunction(managed_objects)
                managed_objects.clear()
            element.clear()
        if len(managed_objects) > 0:
            self.outfunction(managed_objects)
            logging.debug(pretty_sorted_json(class_summary))
            return True
        return False


    def parse_scf_configuration(self):
        logging.debug('Fetching {} of {} Managed Objects...'.format(self.mocount[1], self.mocount[0]))
        logging.debug('Filters:')
        logging.debug('\tMOC: include={}, exclude={}'.format(self.classfilter.include, self.classfilter.exclude))
        logging.debug('\tMO: include={}, exclude={}'.format(self.mofilter.include, self.mofilter.exclude))
        logging.debug('\tVERSION: include={}, exclude={}'.format(self.versionfilter.include, self.versionfilter.exclude))
        logging.debug('\tADAPTATION: include={}, exclude={}'.format(self.adaptationfilter.include, self.adaptationfilter.exclude))
        logging.debug('\tNAME: include={}, exclude={}'.format(self.namefilter.include, self.namefilter.exclude))
        logging.debug('\tPAR: include={}, exclude={}'.format(self.parameterfilter.include, self.parameterfilter.exclude))
        logging.debug('\tVALUE: include={}, exclude={}'.format(self.valuefilter.include, self.valuefilter.exclude))
        managed_objects = []
        class_summary = {}
        for event, element in etree.iterparse(self.filename,
                                              tag=self.motag):
            class_summary.update({element.attrib['class'] : 0})
            if self.fetch_mo(element):
                mo = ActualMo(element, self.ns)
                mo.filter_pars(self.parameterfilter, self.valuefilter)
                if len(mo.element) > 0 or len(mo.element.attrib) > 0:
                    jsonified = mo.jsonify()
                    managed_objects.append(copy.deepcopy(json.loads(jsonified)))
            element.clear()
        logging.debug(pretty_sorted_json(class_summary))
        return managed_objects


    def fetch_mo(self, element):
        return (self.filter_class(element) and
                self.filter_mo(element) and
                self.filter_version(element) and
                self.filter_adaptation(element) and
                self.filter_name(element))


    def filter_class(self, element):
        if markup.MOC_ATTR in element.attrib:
            return self.classfilter.filter(element.attrib[markup.MOC_ATTR])
        else:
            return True


    def filter_mo(self, element):
        if markup.DN_ATTR in element.attrib:
            return self.mofilter.filter(element.attrib[markup.DN_ATTR])
        else:
            return True


    def filter_version(self, element):
        if markup.VERSION_ATTR in element.attrib:
            return self.versionfilter.filter(element.attrib[markup.VERSION_ATTR])
        else:
            return True


    def filter_adaptation(self, element):
        if markup.MOC_ATTR in element.attrib:
            return self.adaptationfilter.filter(element.attrib[markup.MOC_ATTR])
        else:
            return True


    def filter_name(self, element):
        if markup.NAME_ATTR in element.attrib:
            return self.namefilter.filter(element.attrib[markup.NAME_ATTR])
        else:
            return True


    def count_mos_in_file(self):
        logging.debug('Preparing file...')
        count = 0
        filteredcount = 0
        for event, element in etree.iterparse(self.filename,
                                              tag=self.motag):
            count += 1
            if self.fetch_mo(element):
                filteredcount += 1
            element.clear()
        logging.debug('Parsed {count} MOs in {file}'.format(count=count,
                                                            file=self.filename))
        return count, filteredcount


    def insert_mos_to_db(self, managed_objects):
        data = []
        for mo in managed_objects:
            my_db = MODatabase('mo_db')
            mo_data = (mo.dn, mo.moc, str(mo.get_data()))
            data.append(mo_data)
        my_db.insert_mos(data)
