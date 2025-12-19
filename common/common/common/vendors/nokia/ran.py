import re

from common.ranmeta import GENERATION_BY_LABEL

DN_GENERATION_MAP = {
    'GNBCF-': 'lte',
    'TNLSVC-': 'lte',
    'MNL-': 'lte',
    'LNBTS-': 'lte',
    'WNBTS-': 'lte',
    'BTSSCG-': 'gsm',
    'FTM-': 'wcdma',
    'NRBTS-': 'nr5g'
}

FLEXI_SYSTEM_MODULE_E = 'FSME'
FLEXI_SYSTEM_MODULE_F = 'FSMF'
AIRSCALE_SYSTEM_MODULE_A = 'ASIA'


def generation_by_dn(dn):
    """Returns generation label for a DN.

    Args:
        dn (str): a Distinguished Name
    Returns:
        str: generation label for the given dn
    """
    for root_class, generation in DN_GENERATION_MAP.items():
        if re.search(root_class, dn):
            return GENERATION_BY_LABEL.get(generation, None)

    return None
