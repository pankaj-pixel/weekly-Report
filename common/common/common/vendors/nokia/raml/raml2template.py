import logging
import re
import xml.etree.ElementTree as ET

import common.utils.filter as filter


def difference_items(d1, d2):
    result = {}
    for k in d1.keys():
        if k not in d2.keys():
            result[k] = d1[k]
        else:
            v1 = d1[k]
            v2 = d2[k]
            if isinstance(v1, dict) and isinstance(v2, dict):
                result[k] = difference_items(v1, v2)
    return result


def intersection_items(d1, d2):
    result = {}
    for k in d1.keys() & d2.keys():
        v1 = d1[k]
        v2 = d2[k]
        if isinstance(v1, dict) and isinstance(v2, dict):
            result[k] = intersection_items(v1, v2)
        elif isinstance(v1, list):
            result[k] = []
        else:
            result[k] = ''
    return result


class ReferenceFile(object):
    def __init__(self, filename, id, type, filter=filter.Filter()):
        self.filename = filename
        self.id = id
        self.filter = filter
        logging.debug('Filter: {}'.format(self.filter.exclude))
        if type == 20:
            self.namespace = '{raml20.xsd}'
        elif type == 21:
            self.namespace = '{raml21.xsd}'

    def parse(self):
        tree = ET.parse(self.filename)
        raml = tree.getroot()
        ns = self.namespace
        templates = {}
        metas = {}

        #walk_dict(u.ref, [])
        for mo in raml.iter(ns + 'managedObject'):
            if self.filter.filter(mo.attrib['class'].split(':')[-1]):

                key = re.sub('BCF-\d+', 'BCF-${bcfId}', mo.attrib['distName'])

                #key = re.sub('MRBTS-\d+', 'MRBTS-${mrbtsId}', mo.attrib['distName'])
                #key = re.sub('LNBTS-\d+', 'LNBTS-${lnbtsId}', key)
                #key = re.sub('LNCEL-\d+', 'LNCEL-${lncelId}', key)
                #key = re.sub('LCELL-\d+', 'LCELL-${lncelId}', key)

                if key == mo.attrib['distName']:
                    key = re.sub(
                        'RNC-\d+', 'RNC-${rncId}', mo.attrib['distName'])
                    key = re.sub('WBTS-\d+', 'WBTS-${wbtsId}', key)
                    key = re.sub('WCEL-\d+', 'WCEL-${wcelId}', key)

                meta = {
                    mo.attrib['class']: {
                        'version': mo.attrib['version'],
                        'abbrclass': mo.attrib['class'].split(':')[-1],
                        'fqclass': mo.attrib['class']
                    }
                }

                metas.update(meta)

                template = {key: {}}

                for par in list(mo):
                    if par.tag == ns + 'p' and par.text is not None:
                        template[key][par.attrib['name']] = par.text
                    elif par.tag == ns + 'list':
                        items = {}
                        is_scalar = False
                        for i, item in enumerate(list(par)):
                            if item.tag == ns + 'item':
                                it = {}
                                k = i
                                if 'name' in item.attrib:
                                    k = item.attrib['name']
                                for p in list(item):
                                    if p.tag == ns + 'p':
                                        if p.text is not None:
                                            it[p.attrib['name']] = p.text
                                        else:
                                            it[p.attrib['name']] = ''
                                items[k] = it
                            elif item.tag == ns + 'p':
                                is_scalar = True
                                items[i] = item.text
                        if is_scalar:
                            template[key][par.attrib['name']] = list(
                                items.values())
                        else:
                            template[key][par.attrib['name']] = items
                #logging.debug('MO Template: {}'.format(template))
                templates.update(template)
                #logging.debug('Site Template: {}'.format(templates))
            else:
                logging.debug('Filtered {}'.format(mo.attrib['distName']))

        return
