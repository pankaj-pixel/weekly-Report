

def replace_ids(dn_template, ids):
    sanitised_dn_template = _sanitise_dn(dn_template)
    if isinstance(ids, list):
        try:
            dn = sanitised_dn_template.format(*ids)
            return dn
        except KeyError:
            return dn_template
    elif isinstance(ids, dict):
        try:
            dn = sanitised_dn_template.format(**ids)
            return dn
        except KeyError:
            return dn_template

    return dn_template


def _sanitise_dn(dn):
    dn = dn.replace('$', '')
    return dn


def moc_from_dn(dn):
    dn_fragments = dn.split('/')
    rdn = dn_fragments[-1]
    rdn_fragments = rdn.split('-')
    moc = rdn_fragments[0]
    return moc
