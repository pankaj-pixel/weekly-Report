from common.utils.filter import create_filter


def lte_class_filter():
    filter_data = {
        'type': 'include',
        'regex': True,
        'value': [
            '(?:^[A-Za-z.]+:|^)GNBCF$',
            '(?:^[A-Za-z.]+:|^)TNLSVC$',
            '(?:^[A-Za-z.]+:|^)SCTP$',
            '(?:^[A-Za-z.]+:|^)TRSNW$',
            '(?:^[A-Za-z.]+:|^)MPLANENW$',
            '(?:^[A-Za-z.]+:|^)PDH$',
            '(?:^[A-Za-z.]+:|^)SYNCE$',
            '(?:^[A-Za-z.]+:|^)TOP$',
            '(?:^[A-Za-z.]+:|^)TOPP$',
            '(?:^[A-Za-z.]+:|^)TAC$',
            '(?:^[A-Za-z.]+:|^)LTAC$',
            '(?:^[A-Za-z.]+:|^)TNL$',
            '(?:^[A-Za-z.]+:|^)ETHSVC$',
            '(?:^[A-Za-z.]+:|^)IPAPP$',
            '(?:^[A-Za-z.]+:|^)FIREWALL$',
            '(?:^[A-Za-z.]+:|^)PKTFLTR$',
            '(?:^[A-Za-z.]+:|^)FPMUX$',
            '(?:^[A-Za-z.]+:|^)IPNO$',
            '(?:^[A-Za-z.]+:|^)PMTNL$',
            '(?:^[A-Za-z.]+:|^)PPTT$',
            '(?:^[A-Za-z.]+:|^)ETHIF$',
            '(?:^[A-Za-z.]+:|^)ETHLK$',
            '(?:^[A-Za-z.]+:|^)L2SWI$',
            '(?:^[A-Za-z.]+:|^)VLANIF$',
            '(?:^[A-Za-z.]+:|^)BRGPRT$',
            '(?:^[A-Za-z.]+:|^)DSCPTOQMAP$',
            '(?:^[A-Za-z.]+:|^)IBRGPRT$',
            '(?:^[A-Za-z.]+:|^)IPSECC$',
            '(?:^[A-Za-z.]+:|^)TWAMPREFLECT$',
            '(?:^[A-Za-z.]+:|^)IKEP$',
            '(?:^[A-Za-z.]+:|^)IPSECP$',
            '(?:^[A-Za-z.]+:|^)SECPOL$',
            '(?:^[A-Za-z.]+:|^)IPADDRESSV4$',
            '(?:^[A-Za-z.]+:|^)IPIF$',
            '(?:^[A-Za-z.]+:|^)IPRT$',
            '(?:^[A-Za-z.]+:|^)IPRTV6$',
            '(?:^[A-Za-z.]+:|^)QOS$',
            '(?:^[A-Za-z.]+:|^)DSCP2PCPMAP$',
            '(?:^[A-Za-z.]+:|^)DSCP2QMAP$',
            '(?:^[A-Za-z.]+:|^)FSTSCH$',
            '(?:^[A-Za-z.]+:|^)RTPOL$',
            '(?:^[A-Za-z.]+:|^)WNBTS$',
            '(?:^[A-Za-z.]+:|^)XPAP$',
            '(?:^[A-Za-z.]+:|^)XPIF$',
            '(?:^[A-Za-z.]+:|^)XPIFREMOTE$'
        ]
    }
    filter = create_filter(filter_data)
    return filter


def nr5g_class_filter():
    filter_data = {
        'type': 'include',
        'regex': True,
        'value': [
            '(?:^[A-Za-z.]+:|^)TNLSVC',
            '(?:^[A-Za-z.]+:|^)NRSCTP',
            '(?:^[A-Za-z.]+:|^)MPLANENW',
            '(?:^[A-Za-z.]+:|^)TAC',
            '(?:^[A-Za-z.]+:|^)LTAC',
            '(?:^[A-Za-z.]+:|^)TNL',
            '(?:^[A-Za-z.]+:|^)ETHSVC',
            '(?:^[A-Za-z.]+:|^)IPAPP',
            '(?:^[A-Za-z.]+:|^)IPNO',
            '(?:^[A-Za-z.]+:|^)PMTNL',
            '(?:^[A-Za-z.]+:|^)ETHIF',
            '(?:^[A-Za-z.]+:|^)ETHLK',
            '(?:^[A-Za-z.]+:|^)L2SWI',
            '(?:^[A-Za-z.]+:|^)VLANIF',
            '(?:^[A-Za-z.]+:|^)BRGPRT',
            '(?:^[A-Za-z.]+:|^)DSCPTOQMAP',
            '(?:^[A-Za-z.]+:|^)PCP2QMAP',
            '(?:^[A-Za-z.]+:|^)IBRGPRT',
            '(?:^[A-Za-z.]+:|^)IPSECC',
            '(?:^[A-Za-z.]+:|^)IKEP',
            '(?:^[A-Za-z.]+:|^)IPSECP',
            '(?:^[A-Za-z.]+:|^)SECPOL',
            '(?:^[A-Za-z.]+:|^)IPADDRESSV4',
            '(?:^[A-Za-z.]+:|^)IPIF',
            '(?:^[A-Za-z.]+:|^)IPRT',
            '(?:^[A-Za-z.]+:|^)IPRTV6',
            '(?:^[A-Za-z.]+:|^)QOS',
            '(?:^[A-Za-z.]+:|^)DSCP2PCPMAP',
            '(?:^[A-Za-z.]+:|^)DSCP2QMAP',
            '(?:^[A-Za-z.]+:|^)FSTSCH',
            '(?:^[A-Za-z.]+:|^)XPAP',
            '(?:^[A-Za-z.]+:|^)XPIF',
            '(?:^[A-Za-z.]+:|^)XPIFREMOTE'
        ]
    }
    filter = create_filter(filter_data)
    return filter
