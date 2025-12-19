import logging

class DesignDiff:
    def __init__(self, design_a, design_b):
        self.design_a = design_a
        self.design_b = design_b

    def delta(self):
        """Returns dict of the deltas between two designs.

        Returns:
            dict: dictionary of the deltas between the two design objects
        """
        result = {
            'unequal': [],
            'missing': [],
            'additional': []
        }

        if not isinstance(self.design_a, list):
            result.update({'error': 'Design A is not a list'})
            return result

        if not isinstance(self.design_b, list):
            result.update({'error': 'Design B is not a list'})
            return result

        indexes_a = {(
            design['dn_mask'], design['version'], design['technology'],
            design['design_version'], design['design_label'],
        ): idx for idx, design in enumerate(self.design_a)}

        indexes_b = {(
            design['dn_mask'], design['version'], design['technology'],
            design['design_version'], design['design_label'],
        ): idx for idx, design in enumerate(self.design_b)}

        logging.debug(f'Found {len(indexes_a)} indexes in A')
        logging.debug(f'Found {len(indexes_b)} indexes in B')

        additional = self._index_diff(indexes_b, indexes_a)
        missing = self._index_diff(indexes_a, indexes_b)
        unequals = [*self._unequal(indexes_a, indexes_b)]

        logging.debug(f'Found {len(additional)} additional')
        logging.debug(f'Found {len(missing)} missing')
        logging.debug(f'Found {len(unequals)} unequal')

        result.update({
            'missing': [*missing],
            'additional': [*additional],
            'unequal': [*unequals]
        })

        return result

    def _index_diff(self, indexes_a, indexes_b):
        set_a = set(indexes_a)
        set_b = set(indexes_b)

        missing = set_b.difference(set_a)
        return missing

    def _unequal(self, indexes_a, indexes_b):
        for index_a, idx_a in indexes_a.items():
            if index_a in indexes_b:
                idx_b = indexes_b.get(index_a, 0)
                temp_a = self.design_a[idx_a]
                temp_b = self.design_b[idx_b]
                unequal = self._compare_template(temp_a, temp_b)
                if len(unequal) > 0:
                    yield {':'.join([str(x) for x in index_a]): unequal}

    def _compare_template(self, temp_a, temp_b):
        result = []
        for key, value in temp_a.items():
            if key not in temp_b:
                result.append((key, value, None))
            else:
                if value != temp_b[key]:
                    result.append([key, value, temp_b[key]])
        return result
