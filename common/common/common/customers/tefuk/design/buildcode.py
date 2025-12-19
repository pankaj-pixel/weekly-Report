"""Module for working with VMO2 Build Code strings.

"""
import re


class TrsBuildCode(str):
    """A VMO2 Build Code string.

    A representation of a VMO2 transmission Build Code string.  A build code
    is comprised of nine, underscore separated blocks of characters that
    define the transmission configuration.

    e.g. 4A_SA_C12D_FSMFB_001G01_SExxxx_Q3A_SxACxA_Axxxxxxxxx

    The blocks/hunks represent:
    1 - Technology
    2 - Operators
    3 - Topology
    4 - Hardware
    5 - Backhaul Ports
    6 - Synchronisation
    7 - Quality of Service
    8 - Shaping and Access Control
    9 - Optional

    """
    @property
    def technology(self):
        return self.split('_')[0]

    @property
    def operators(self):
        return self.split('_')[1]

    @property
    def topology(self):
        return self.split('_')[2]

    @property
    def hardware(self):
        return self.split('_')[3]

    @property
    def bh_ports(self):
        return self.split('_')[4]

    @property
    def sync(self):
        return self.split('_')[5]

    @property
    def qos(self):
        return self.split('_')[6]

    @property
    def shaping_ac(self):
        return self.split('_')[7]

    @property
    def optional(self):
        return self.split('_')[8]

    def hunk_by_index(self, index):
        """Returns a hunk of the Build Code by its index.

        Args:
            index (int): the index of the hunk to be returned
        Returns:
            str: value of the hunk at index
        """
        if index < 2:
            return self.technology
        elif index < 5:
            return self.operators
        elif index < 10:
            return self.topology
        elif index < 16:
            return self.hardware
        elif index < 23:
            return self.bh_ports
        elif index < 30:
            return self.sync
        elif index < 34:
            return self.qos
        elif index < 41:
            return self.shaping_ac
        elif index < 52:
            return self.optional
        else:
            return self


class TrsBuildMask(TrsBuildCode):
    """A VMO2 Build Code mask.

    A regular expression that can be used to match Buid Codes.

    e.g. 4A_TF_SNGL_FSMF[BA]_001G01_SE...._(Q2A|Q3B)_S.[^IBG]C.A_A

    """

    def unique_by_char(self, positives, negatives):
        """Returns a Build Mask regex that matches all build codes in positives
        and none of the build codes in negatives matching by each character in
        turn.

        Args:
            positives (list): list of build codes to match
            negatives (list): list of build codes not to match
        Returns:
            str: a Build Mask regex
        """
        mask = [x for x in self]
        positives_by_index = []
        negatives_by_index = []
        for index in range(0, 52):
            positive_chars = [x[index] for x in positives]
            negative_chars = [x[index] for x in negatives]
            positives_by_index.append(positive_chars)
            negatives_by_index.append(negative_chars)

        for index in range(0, 52):
            only_negatives = {
                x for x in negatives_by_index[index]
                if x not in positives_by_index[index]
            }
            if mask[index] != '.':
                pass
            elif len(only_negatives) > 0:
                mask[index] = '[^{}]'.format(''.join(sorted(only_negatives)))
            else:
                pass

        return ''.join(mask)

    def unique_by_hunk(self, positives, negatives):
        """Returns a Build Mask regex that matches all build codes in positives
        and none of the build codes in negatives matching by each hunk in turn.

        Args:
            positives (list): list of build codes to match
            negatives (list): list of build codes not to match
        Returns:
            str: a Build Mask regex
        """
        mask_hunks = self.split('_')
        positives_by_hunk = []
        negatives_by_hunk = []
        for index in range(0, 9):
            positive_hunks = [x.split('_')[index] for x in positives]
            negative_hunks = [x.split('_')[index] for x in negatives]
            positives_by_hunk.append(positive_hunks)
            negatives_by_hunk.append(negative_hunks)

        for index in range(0, 9):
            unique_positives = {
                x for x in positives_by_hunk[index]
            }
            unique_negatives = {
                x for x in negatives_by_hunk[index]
            }
            if unique_positives.isdisjoint(unique_negatives):
                regexp = '({})'.format('|'.join(sorted(unique_positives)))
                mask_hunks[index] = regexp

        return '_'.join(mask_hunks)

    def validate_mask(self, positives, negatives):
        """Returns result for whether the Build Mask matches all build codes in
        positives and none of the build codes in negatives.

        Args:
            positives (list): list of build codes to match
            negatives (list): list of build codes not to match
        Returns:
            bool: result of the validation.  True == validation passed
        """
        result = True
        for build_code in positives:
            if not re.match(self, build_code):
                result = False

        for build_code in negatives:
            if re.match(self, build_code):
                result = False

        return result

    def matching_build_codes(self, build_codes):
        """Returns build codes that match the Build Mask.

        Args:
            build_codes (list): list of build codes to match
        Returns:
            list: list of build codes that match the Build Mask
        """
        return [x for x in build_codes if re.match(self, x)]

    @staticmethod
    def common_mask(build_codes):
        """Returns a Build Mask regex containing common characters in each
        build code in build codes.

        Args:
            build_codes (list): list of build codes
        Returns:
            str: regex string containing only common characters and wildcards
        """
        mask = []
        for idx in range(0, 52):
            chars = {x[idx] for x in build_codes}
            if len(chars) == 1:
                char = chars.pop()
                if char.lower() == 'x':
                    mask.append(char.lower())
                else:
                    mask.append(char.upper())
            else:
                mask.append('.')
        return ''.join(mask)
