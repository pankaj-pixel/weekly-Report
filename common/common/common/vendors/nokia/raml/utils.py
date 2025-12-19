import logging
import re
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass

from common.database.models.nokia import ParameterDefinitionsTable
from common.utils.filter import Filter, scf_equipment_filter
from common.utils.format import pretty_sorted_json
from common.vendors.nokia.raml.dn import moc_from_dn
from common.vendors.nokia.raml.mo import ManagedObject

logger = logging.getLogger()


@dataclass
class Mismatch:
    dn: str
    abbr_name: str = None
    value1: str = None
    value2: str = None

    def ascsv(self, _type='mismatch'):
        return ','.join([
            _type, self.dn, str(self.abbr_name),
            str(self.value1), str(self.value2)
        ])


def parse_raml(filename):
    return ET.parse(filename)


def raml_to_internal(filename, version=20):
    tree = parse_raml(filename)
    root = tree.getroot()

    schema = f'{{raml{version}.xsd}}'
    mo_tag = f'{schema}managedObject'

    mos = []

    for element in root.iter(tag=mo_tag):
        mo = ManagedObject(element)
        dictified = mo.as_dict()
        mos.append(dictified)

    return mos


def raml20_to_internal(filename):
    return raml_to_internal(filename, 20)


def raml21_to_internal(filename):
    return raml_to_internal(filename, 21)


def content_summary(filename):
    raml20_mos = raml20_to_internal(filename)
    raml21_mos = raml21_to_internal(filename)

    mos = [*raml20_mos, *raml21_mos]

    class_abbrs = [
        f'{mo.get("adaptation", "MOC")}:{mo.get("class", "MOC")}' for mo in mos]
    class_summary = {moc: class_abbrs.count(moc) for moc in class_abbrs}
    dns = [mo.get('dn', 'DN') for mo in mos]

    _print_summary(class_summary, 'Managed Object Classes')
    _print_summary(dns, 'DNs')

    logger.debug(f'MOCs: {class_summary}')
    logger.debug(f'DNs: {dns}')

    return class_summary, dns


def _print_summary(summary, title='RAML summary'):
    prettified = pretty_sorted_json(summary)

    logger.info(f'{title}: {prettified}')


def anonymise_dn(dn):
    class_abbrs = [
        'BSC', 'BCF', 'BTS', 'RNC', 'WBTS', 'MRBTS', 'LNBTS', 'NRBTS'
    ]

    for id_class in class_abbrs:
        regexp = fr'{id_class}-\d+'
        replacement = f'{id_class}-${{mrbtsId}}'
        dn = re.sub(regexp, replacement, dn)
    return dn


def compare_raml(file1, file2, version=20, perform=31, anonymise=False):
    table = ParameterDefinitionsTable()
    binds = {'Modification': 'unmodifiable'}
    unmodifiable = table.select(binds=binds, where_fields=binds.keys())
    unmodifiable_ids = [row.ID for row in unmodifiable]

    if version == 20:
        mos1 = raml20_to_internal(file1)
        mos2 = raml20_to_internal(file2)
    elif version == 21:
        mos1 = raml21_to_internal(file1)
        mos2 = raml21_to_internal(file2)
    else:
        mos1 = raml20_to_internal(file1)
        mos2 = raml20_to_internal(file2)

    logger.debug(f'MOs fileA={len(mos1)}')
    logger.debug(f'MOs fileB={len(mos2)}')

    if anonymise:
        mos1 = {anonymise_dn(mo['dn']): mo for mo in mos1}
        mos2 = {anonymise_dn(mo['dn']): mo for mo in mos2}
    else:

        mos1 = {mo['dn']: mo for mo in mos1}
        mos2 = {mo['dn']: mo for mo in mos2}

    dns1 = mos1.keys()
    dns2 = mos2.keys()

    missing_dns = []
    additional_dns = []
    missing_pars = []
    additional_pars = []
    mismatched_pars = []

    if perform & 1 > 0:
        missing_dns = [Mismatch(dn=dn) for dn in dns2 if dn not in dns1]
        logger.debug(f'Missing fileA={len(missing_dns)}')

    if perform & 2 > 0:
        additional_dns = [Mismatch(dn=dn) for dn in dns1 if dn not in dns2]
        logger.debug(f'Additional fileA={len(additional_dns)}')

    missing_pars = []
    additional_pars = []
    mismatched_pars = []

    matching_mos = [
        (mos1[dn], mos2[dn]) for dn in dns1
        if dn in mos1 and dn in mos2
    ]

    logger.debug(f'Matching={len(matching_mos)}')

    for mo1, mo2 in matching_mos:
        dn = mo1['dn']
        class_abbr = moc_from_dn(dn)

        if mo1['parameters'] != mo2['parameters']:
            pars1 = mo1['parameters']
            pars2 = mo2['parameters']

            if perform & 4 > 0:
                missing = [
                    Mismatch(
                        dn=dn,
                        abbr_name=f'{abbr_name}{" (unmodifiable)" if "-".join([class_abbr, abbr_name]) in unmodifiable_ids else ""}',
                        value1=None,
                        value2=pars2[abbr_name]
                    )
                    for abbr_name in pars2.keys()
                    if abbr_name not in pars1.keys()
                    # and f'{class_abbr}-{abbr_name}' not in unmodifiable_ids
                ]
                missing_pars.extend(missing)

            if perform & 8 > 0:
                additional = [
                    Mismatch(
                        dn=dn,
                        abbr_name=abbr_name,
                        value1=pars1[abbr_name],
                        value2=None
                    )
                    for abbr_name in pars1.keys()
                    if abbr_name not in pars2.keys()
                    and pars1[abbr_name] is not None
                ]
                additional_pars.extend(additional)

            if perform & 16 > 0:
                mismatched = [
                    Mismatch(
                        dn=dn,
                        abbr_name=abbr_name,
                        value1=pars1[abbr_name],
                        value2=pars2[abbr_name]
                    )
                    for abbr_name in pars1.keys() if abbr_name in pars2.keys()
                    and pars1[abbr_name] != pars2[abbr_name]
                    and 'MRBTS-' not in str(pars1[abbr_name])
                    and 'MRBTS-' not in str(pars2[abbr_name])
                    and not re.match(r'([0-9]{1,3}\.){3}[0-9]{1,3}', str(pars1[abbr_name]))
                    and not re.match(r'([0-9]{1,3}\.){3}[0-9]{1,3}', str(pars2[abbr_name]))
                ]
                mismatched_pars.extend(mismatched)

    #_print_summary([asdict(x) for x in missing_dns], 'Missing DNs:')
    #_print_summary([asdict(x) for x in additional_dns], 'Additional DNs:')
    #_print_summary([asdict(x) for x in missing_pars], 'Missing pars:')
    #_print_summary([asdict(x) for x in additional_pars], 'Additional pars:')
    #_print_summary([asdict(x) for x in mismatched_pars], 'Mismatched pars:')

    return missing_dns, additional_dns, missing_pars, additional_pars, mismatched_pars


def strip_xml_by_moc(filename, moc_filter=Filter(), dn_filter=Filter(), version=20):

    tree = parse_raml(filename)
    root = tree.getroot()

    remove = []

    cmdata = root.find(f'.//{{raml{version}.xsd}}cmData')
    mo_tag = f'{{raml{version}.xsd}}managedObject'

    remove = [
        element for element in root.iter(tag=mo_tag)
        if any([
            not moc_filter.filter(element.attrib['class']),
            not dn_filter.filter(element.attrib['distName'])
        ])
    ]

    logger.info(f'Stripping {len(remove)} MOs...')

    for element in remove:
        cmdata.remove(element)

    outfile = filename.replace('.xml', '_stripped.xml')

    ET.ElementTree(root).write(
        outfile,
        encoding='UTF-8',
        xml_declaration=True,
        short_empty_elements=False
    )

    return outfile


def compare_result_csv(results, outfile='/tmp/compare.csv'):
    (missing_dns, additional_dns, missing_pars,
     additional_pars, mismatched_pars) = results

    rows = []

    missing_dns_rows = [item.ascsv('missing_dn') for item in missing_dns]
    additional_dns_rows = [item.ascsv('additional_dn')
                           for item in additional_dns]
    missing_pars_rows = [item.ascsv('missing_par') for item in missing_pars]
    additional_pars_rows = [item.ascsv('additional_par')
                            for item in additional_pars]
    mismatched_pars_rows = [item.ascsv('mismatched_par')
                            for item in mismatched_pars]

    rows.append('type,dn,abbr_name,value1,value2')

    rows.extend(missing_dns_rows)
    rows.extend(additional_dns_rows)
    rows.extend(missing_pars_rows)
    rows.extend(additional_pars_rows)
    rows.extend(mismatched_pars_rows)

    with open(outfile, 'w') as fh:
        fh.writelines([f'{line}\n' for line in rows])


def equipment_templates_from_raml20(filename, q_code='QCODE', dn_filter=Filter(), bands=82):
    mos = raml_to_internal(filename, version=20)
    moc_filter = scf_equipment_filter()
    output = []
    obj = {
        'dn': 'dn_mask',
        'class': 'class_abbr',
        'version': 'version',
        'template': 'template',
        'parameters': 'data',
        'adaptation': 'adaptation',
        'fqclass': 'fqclass',
        'instance': 'instance',
        'rdn': 'rdn'
    }
    for mo in mos:
        include = moc_filter.filter(mo['class']) and dn_filter.filter(mo['dn'])
        if include:
            dn_mask = anonymise_dn(mo['dn'])
            template = {
                obj[key]: mo[key] for key in obj.keys()
            }
            template.update({
                'operator': 1,
                'q_code': q_code,
                'bands': bands,
                'reference': None,
                'dn_mask': dn_mask
            })
            output.append(template)

    return output
