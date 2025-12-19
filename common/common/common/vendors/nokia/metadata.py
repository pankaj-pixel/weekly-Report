import re

DN_ADAPTATION_MAP = {
    'GNBCF-': 'com.nokia.srbts.gsm',
    'TNLSVC-': 'com.nokia.srbts.tnl',
    'MNL-': 'com.nokia.srbts.mnl',
    'LNBTS-': 'NOKLTE',
    'WNBTS-': 'com.nokia.srbts.wcdma',
    'BTSSCG-': 'NOKBTSFM',
    'FTM-': 'NOKFTM',
    'NRBTS-': 'com.nokia.srbts.nrbts'
}

DN_VERSION_MAP = {
    'GNBCF-': 'GSM{major}_{minor}_{patch}',
    'TNLSVC-': 'TNL{major}_{minor}_{patch}',
    'MNL-': 'MNL{major}_{minor}_{patch}',
    'LNBTS-': 'xL{major}_{minor}_{patch}',
    'WNBTS-': 'WCDMA{major}_{minor}_{patch}',
    'BTSSCG-': 'GF|EX{major}',
    'FTM-': 'WBTS{major}_{minor}_{patch}',
    'NRBTS-': '5G{major}_{minor}_{patch}',
}


DN_REGEXP = r'(?:PLMN-PLMN\/)?(?:[A-Z_]+-[0-9_A-Z]+\/)+' \
    r'(?:[A-Z_]+-[0-9_A-Z]+){1}'


def adaptation_from_dn(dn):
    """Returns adaptation for a DN.

    Args:
        dn (str): a Distinguished Name
    Returns:
        str: adaptation for the given dn
    """
    for root_class, adaptation in DN_ADAPTATION_MAP.items():
        if re.search(root_class, dn):
            return adaptation

    return None


def version_from_dn(dn):
    """Returns version label for a DN.

    Args:
        dn (str): a Distinguished Name
    Returns:
        str: version label for the given dn
    """
    for root_class, version in DN_VERSION_MAP.items():
        if re.search(root_class, dn):
            return version

    return None
