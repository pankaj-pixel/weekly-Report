import ipaddress
import logging

logger = logging.getLogger()


class DatabuildRow:
    def __init__(self, row, context=None, rules={}):
        self.rules = rules
        self.context = context
        self.row = self._apply_rules(row)

    def _apply_rules(self, row):
        for label, rule in self.rules.items():
            if label == rule.INTERNAL_ID:
                current_value = row[label]
                new_value = rule(row).result
                logger.info(
                    f'Modifying {label}: {current_value}=>{new_value}'
                )
                row[label] = new_value
            else:
                new_value = rule(row)
                logger.info(f'Adding {label}={new_value} to databuild')
                row[label] = new_value

        return row
