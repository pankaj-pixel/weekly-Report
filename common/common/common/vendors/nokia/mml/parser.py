import ipaddress
import re


class MMLOutput:
    COMMAND_EXECUTED = r'^\s*COMMAND EXECUTED\s*'
    HEADER = r'^\s*FlexiBSC\s+.+\d+-\d+-\d+\s+\d+:\d+:\d+\s*'
    LOADING = r'^\s*LOADING PROGRAM VERSION\s*.+'

    def __init__(self, raw):
        self.raw = raw
        self.lines = self.raw.splitlines()

    def trxs(self, ids=[]):
        config = self._ero(ids)
        return config

    def bcsus(self):
        return self._dds()

    def site_overview(self, bcf_id):
        return self._eei(bcf_id)

    def bcsu_ips(self, bcsu_id=None):
        return self._qri(bcsu_id)

    def _ero(self, ids):
        def id_fn(data):
            id,  = [
                (pars['btsId'], pars['trxId']) for trx, pars in data.items()
            ]
            return id

        record_start = r'^\s+ADM\.STATE\s+OP\.STATE'
        record_break = r'(^\s+ADM\.STATE\s+OP\.STATE|^\s*COMMAND EXECUTED\s*)'
        ready = False
        reading = False
        record = []
        result = {}
        for idx, line in enumerate(self.lines):
            save_args = (
                record_break, line, record, ids, result, id_fn, ERORecord)
            if reading and len(record) > 0:
                result, record = self._save(save_args)

            ready, reading = self._end_command(line, ready, reading)
            ready = self._matching_line(self.LOADING, line, ready)
            ready = self._matching_line(self.HEADER, line, ready)
            reading = self._matching_line(record_start, line, reading)

            if ready and reading:
                record.append(line)
        return result

    def _dds(self):
        record_start = r'WELCOME TO SERVICE TERMINAL DIALOGUE'
        ready = False
        reading = False
        records = []
        result = {}
        for idx, line in enumerate(self.lines):

            if len(records) > 0 and not ready and not reading:
                result = ServiceTerminalDDSRecord(records).parse()
                return result

            ready, reading = self._end_command(line, ready, reading)
            ready = self._matching_line(self.LOADING, line, ready)
            ready = self._matching_line(self.HEADER, line, ready)
            reading = self._matching_line(record_start, line, reading)

            if ready and reading:
                records.append(line)
        return result

    def _eei(self, bcf_id):
        record_start = self.HEADER
        ready = False
        reading = False
        records = []
        result = {}
        for idx, line in enumerate(self.lines):

            if len(records) > 0 and not ready and not reading:
                result = EEIRecord(records).parse()
                if result.get('bcf', {}).get('id', None) != bcf_id:
                    return {}
                return result

            ready, reading = self._end_command(line, ready, reading)
            ready = self._matching_line(self.LOADING, line, ready)
            ready = self._matching_line(self.HEADER, line, ready)
            reading = self._matching_line(record_start, line, reading)

            if ready and reading:
                records.append(line)
        return result

    def _qri(self, bcsu_id=None):
        record_start = r'BCSU-(\d)'
        record_break = r'(BCSU-(\d)|^\s*COMMAND EXECUTED\s*)'
        command = r'(\s*<\s*[Z]+QRI|QRI):.+VLAN420'

        ready = False
        reading = False
        command_start = False
        record = []
        result = {}
        for idx, line in enumerate(self.lines):
            if re.match(command, line):
                command_start = True

            if command_start:
                save_args = (
                    record_break, line, record, [], result, lambda x: [],
                    QRIRecord)
                if reading and len(record) > 0:
                    result, record = self._save(save_args)

                ready = self._matching_line(self.LOADING, line, ready)
                ready = self._matching_line(self.HEADER, line, ready)
                reading = self._matching_line(record_start, line, reading)

                if ready and reading:
                    record.append(line)

            command_start, foo = self._end_command(line, command_start, False)

        if bcsu_id is not None:
            for bcsu, details in result.items():
                if int(bcsu_id) == details['bcsu_id']:
                    return details
        return result

    def _matching_line(self, regexp, line, state):
        if re.match(regexp, line):
            return True
        return state

    def _end_command(self, line, ready, reading):
        if re.match(self.COMMAND_EXECUTED, line):
            return False, False
        return ready, reading

    def _save(self, args):
        regexp, line, lines, ids, result, id_fn, record_class = args
        if re.match(regexp, line):
            record = record_class(lines)
            data = record.parse()
            id = id_fn(data)
            if id in ids or len(ids) == 0:
                result.update(data)
            return result, []
        return result, lines


class ERORecord:
    def __init__(self, lines):
        self.lines = lines

    def parse(self):
        data = {}
        for line in self.lines:
            data.update(self._bcf_id(line))
            data.update(self._bts_id(line))
            data.update(self._trx_id(line))
            data.update(self._bcsu_id(line))
            data.update(self._gtrx(line))
            data.update(self._pref(line))
            data.update(self._freq(line))
            data.update(self._tsc(line))
            data.update(self._rtsl(line))
            data.update(self._pcm(line))
        key = 'bts_{}:trx_{}'.format(data['btsId'], data['trxId'])
        return {key: data}

    def _bcf_id(self, line):
        bcf_id = re.match(r'\s*BCF-(\d+)\s+', line)
        if bcf_id:
            return {'bcfId': int(bcf_id.group(1))}
        return {}

    def _bts_id(self, line):
        bts_id = re.match(r'\s*BTS-(\d+)\s+', line)
        if bts_id:
            return {'btsId': int(bts_id.group(1))}
        return {}

    def _trx_id(self, line):
        trx_id = re.match(r'\s*TRX-(\d+)\s+', line)
        if trx_id:
            return {'trxId': int(trx_id.group(1))}
        return {}

    def _bcsu_id(self, line):
        bcsu_id = re.match(r'\s*BCSU-(\d+)\b', line)
        if bcsu_id:
            return {'bcsu_id': int(bcsu_id.group(1))}
        return {}

    def _gtrx(self, line):
        gtrx = re.match(r'\s*GTRX\s+((Y|N))\s+', line)
        if gtrx:
            return {'gtrx': gtrx.group(1)}
        return {}

    def _pref(self, line):
        pref = re.match(r'.+\s+PREF\s+((P|N))\b', line)
        if pref:
            return {'pref': pref.group(1)}
        return {}

    def _freq(self, line):
        freq = re.match(r'\s*FREQ\s+(\d+)\s+', line)
        if freq:
            return {'freq': int(freq.group(1))}
        return {}

    def _tsc(self, line):
        tsc = re.match(r'.+\s+TSC\s+(\d+)\s+', line)
        if tsc:
            return {'tsc': int(tsc.group(1))}
        return {}

    def _rtsl(self, line):
        rtsls = {}
        for rtsl in range(0, 8):
            regexp = r'^\s+{}\s+(?:-\s+-|\d+(?:-|\s)\s+(?:\d+|\s)\s+' \
                     r'(?:-|\d+))\s+([A-Z]+)\s+(?:-|[0-9])\s+[A-Z]+\s+[A-Z]+'
            regexp = regexp.format(rtsl)
            ch = re.match(regexp, line)
            key = 'ch{}'.format(rtsl)
            if ch:
                rtsls.update({key: ch.group(1)})
        return rtsls

    def _pcm(self, line):
        regexp = r'^\s+\d+\s+(\d+)(?:-|\s)\s+(?:\d+|\s)\s+' \
                 r'(?:-|\d+)\s+[A-Z]+\s+(?:-|[0-9])\s+[A-Z]+\s+[A-Z]+'
        pcm = re.match(regexp, line)
        if pcm:
            return {'pcm': int(pcm.group(1))}
        return {}


class ServiceTerminalDDSRecord:
    def __init__(self, lines):
        self.lines = lines

    def parse(self):
        data = {}
        for line in self.lines:
            data.update(self._bcsu(line))
        return data

    def _bcsu(self, line):
        bcsu = re.match(r'^(BCSU-\d+)\s+([0-9]{4})\s+([A-F0-9]{4})\s+'
                        r'(\w\w-\w\w)(?:$|\s+([A-Z-0-9]+)$)', line)
        if bcsu:
            bcsu_key = bcsu.group(1).replace('-', '_')
            return {
                bcsu_key: {
                    'unit': bcsu.group(1),
                    'phys': bcsu.group(2),
                    'lga': bcsu.group(3),
                    'state': bcsu.group(4),
                    'info': bcsu.group(5)
                }
            }
        return {}


class EEIRecord:
    def __init__(self, lines):
        self.lines = lines

    def parse(self):
        data = {}
        for line in self.lines:
            data.update(self._bcf(line))
        return data

    def _bcf(self, line):
        bcf = re.match(
            r'^BCF-(\d{4})\s+([A-Z0-9]+\s*[A-Z0-9]+)\s+(U|L)\s+'
            r'(WO|BL-[A-Z]+)\s+(\d)\s+(BS[0-9A-Z]+)\s+(WO|BL)', line)
        if bcf:
            return {
                'bcf': {
                    'id': int(bcf.group(1)),
                    'type': bcf.group(2),
                    'admin_state': bcf.group(3),
                    'op_state': bcf.group(4),
                    'bcsu_id': int(bcf.group(5)),
                    'd_name': bcf.group(6),
                    'd_state': bcf.group(7)
                }
            }
        return {}


class QRIRecord:
    def __init__(self, lines):
        self.lines = lines

    def parse(self):
        data = {}
        for line in self.lines:
            data.update(self._bcsu(line))
            data.update(self._details(line))

        key = 'bcsu_{}'.format(data['bcsu_id'])
        return {key: data}

    def _bcsu(self, line):
        bcsu = re.match(r'^\s*BCSU-(\d)', line)
        if bcsu:
            return {'bcsu_id': int(bcsu.group(1))}
        return {}

    def _details(self, line):
        details = re.match(r'^\s+(VLAN\d+)\s+([A-Z]+)\s+(\d+)\s+([A-Z])+\s+\('
                           r'*((?:[0-9]{1,3}\.){3}[0-9]{1,3})\/(\d+)\)*', line)
        if details:
            return {
                'interface': details.group(1),
                'admin_state': details.group(2),
                'mtu': int(details.group(3)),
                'addr_attr': details.group(4),
                'ip_address': ipaddress.IPv4Address(details.group(5)),
                'netmask': int(details.group(6)),
            }
        return {}
