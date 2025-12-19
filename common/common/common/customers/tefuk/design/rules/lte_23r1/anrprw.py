import logging

import common.customers.tefuk.constants as constants
from common.customers.tefuk.design.rules.base import RuleSet
from common.customers.tefuk.design.rules.engine import Condition, Fact
from common.customers.tefuk.design.rules.engine.conditions import (is_tefuk,
                                                                   is_vfuk)

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)

CLASS_ABBR = 'ANRPRW'


def create_instance_rule(fact, *args):
    logger.debug(f'Create ANPRW instance: {args}')
    operator = args[2]
    operator_template = args[3]
    operators = args[4]
    return operator == operator_template and operator & operators > 0


class RuleSetANRPRW(RuleSet):

    @property
    def tef_rules(self):
        ########################################################################
        # INSTANCE RULES
        ########################################################################
        RULE_1A = {
            '${instance}': 0,
            'anrUtraEcNoThres': 12,
            'anrUtraRscpThres': 0,
            'cellsToApplyList': [*self.data.tef_cell_list],
            'utraCarrierFreq': 2963
        }
        RULE_1B = {
            '${instance}': 1,
            'anrUtraEcNoThres': 12,
            'anrUtraRscpThres': 0,
            'cellsToApplyList': [*self.data.tef_cell_list],
            'utraCarrierFreq': 10637
        }
        RULE_1C = {
            '${instance}': 2,
            'anrUtraEcNoThres': 32,
            'anrUtraRscpThres': 35,
            'cellsToApplyList': [*self.data.tef_cell_list],
            'utraCarrierFreq': 3050
        }

        ########################################################################
        # INSTANCE CREATION LOGIC/DATA
        ########################################################################
        INSTANCE_DATA = [
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1A',
                           fn=create_instance_rule, verbose=False),
                 is_tefuk],
                RULE_1A,
                [
                    constants.TEFUK,
                    self.template['operator'],
                    self.data.site_databuild.operators(
                        node_id=self.data.site_id)
                ]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1B',
                           fn=create_instance_rule, verbose=False),
                 is_tefuk],
                RULE_1B,
                [
                    constants.TEFUK,
                    self.template['operator'],
                    self.data.site_databuild.operators(
                        node_id=self.data.site_id)
                ]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1C',
                           fn=create_instance_rule, verbose=False),
                 is_tefuk],
                RULE_1C,
                [
                    constants.TEFUK,
                    self.template['operator'],
                    self.data.site_databuild.operators(
                        node_id=self.data.site_id)
                ]
            )
        ]

        return INSTANCE_DATA

    @property
    def vf_rules(self):
        RULE_1D = {
            '${instance}': 10,
            'anrUtraEcNoThres': 12,
            'anrUtraRscpThres': 0,
            'cellsToApplyList': [*self.data.vf_cell_list],
            'utraCarrierFreq': 2938
        }
        RULE_1E = {
            '${instance}': 11,
            'anrUtraEcNoThres': 12,
            'anrUtraRscpThres': 0,
            'cellsToApplyList': [*self.data.vf_cell_list],
            'utraCarrierFreq': 10687
        }

        INSTANCE_DATA = [
            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1D',
                           fn=create_instance_rule, verbose=False),
                 is_vfuk],
                RULE_1D,
                [
                    constants.VFUK,
                    self.template['operator'],
                    self.data.site_databuild.operators(
                        node_id=self.data.site_id)
                ]
            ),

            (
                [Condition(title=f'{CLASS_ABBR}.Rule_1E',
                           fn=create_instance_rule, verbose=False),
                 is_vfuk],
                RULE_1E,
                [
                    constants.VFUK,
                    self.template['operator'],
                    self.data.site_databuild.operators(
                        node_id=self.data.site_id)
                ]
            )
        ]

        return INSTANCE_DATA

    def apply(self):
        fact = Fact(self.data)

        rules = self.tef_rules
        rules.extend(self.vf_rules)

        self.multiple_instances(CLASS_ABBR, rules, fact)
        return
