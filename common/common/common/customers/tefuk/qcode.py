import re


class QuantumCode(object):
    TECHNOLOGY = {
        'L': 1,
        '4': 1,
        'U': 2,
        '3': 2,
        'G': 4,
        '2': 4
    }

    PLATFORM = {
        'f': 1,
        'A': 2,
        'z': 4,
        '6': 8,
        'U': 16
    }

    VENDOR = {
        'K': 1,
        'N': 1,
        'E': 2,
        'H': 4
    }

    def __init__(self, qcode):
        self.qcode = self.strip(qcode)
        self.validate()

    def validate(self):
        pass

    @classmethod
    def strip(cls, qcode):
        qcode = qcode.split('_')[0]
        qcode = qcode.strip()
        return qcode

    def technology_char(self):
        return self.qcode[0]

    def technology(self):
        technology_char = self.technology_char()
        return self.TECHNOLOGY[technology_char]

    def platform_char(self):
        return self.qcode[1]

    def platform(self):
        platform_char = self.platform_char()
        return self.PLATFORM[platform_char]

    def vendor_char(self):
        return self.qcode[2]

    def vendor(self):
        vendor_char = self.vendor_char()
        return self.VENDOR[vendor_char]

    @classmethod
    def is_layer_group(self, chars):
        match = re.match('[0-6][0-6][a-z0]', chars)
        return match


class NokiaLte(QuantumCode):
    GROUP_BAND = {
        0: 2,
        1: 16,
        2: 64,
        3: 128,
        4: 256,
        5: 4
    }

    SECTORS_OFFSET = {
        'L': 3,
        '4': 7
    }

    def validate(self):
        regexp = '[L4][fAz6U][KNEH]([A-Z0-9]{4})*([0-6][0-6][a-z0]){1,6}.*'
        valid = re.match(regexp, self.qcode)
        if not valid:
            raise ValueError('Invalid quantum code: {}'.format(self.qcode))

    def groups(self):
        offset = self.SECTORS_OFFSET[self.technology_char()]
        size = 3
        layers = []
        for i in range(0, len(self.GROUP_BAND)):
            start = (i * 3) + offset
            end = start + size
            layer_chars = self.qcode[start:end]
            layers.append(layer_chars)
        result = filter(self.is_layer_group, layers)
        return result

    def supported_sectors(self, band=65535):
        layers = self.groups()
        result = 0
        for index, chars in enumerate(layers):
            sectors_int = int(chars[0])
            sectors_ints = [x for x in range(0, sectors_int)]
            sectors_bins = [2**x for x in sectors_ints]
            for sector in sectors_bins:
                if band & self.GROUP_BAND[index] > 0:
                    result |= sector
        return result

    def system_module(self):
        if self.qcode[0] == '4':
            regexp = '[L4][fAz6U][KNEH]([A-Z0-9]{4})'
            chars = re.match(regexp, self.qcode).group(1)
            smod = chars[1]
            return smod
        elif self.qcode[0] == 'L':
            regexp = '[L4][fAz6U][KNEH]([0-6][0-6][a-z0]){1,6}(.*)'
            chars = re.match(regexp, self.qcode).group(2)
            smod = chars[1]
            return smod
        return ''
