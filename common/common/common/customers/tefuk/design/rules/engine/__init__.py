import logging
from functools import reduce

logger = logging.getLogger()


class Fact:
    def __init__(self, item):
        self.item = item

    def __repr__(self):
        return f'<Fact item={self.item}>'


class Condition:
    def __init__(self, title, fn=None, verbose=True):
        self.title = title
        self.fn = fn if fn is not None else lambda item, *args: True
        self.verbose = verbose

    def __repr__(self):
        return f'<Condition title={self.title}>'

    def evaluate(self, fact, *args):
        result = self.fn(fact.item, *args)
        if self.verbose:
            logger.info(
                f'Condition {self.title} is {result} for {fact}')
        return result


class Action:
    def __init__(self, content=None, fn=None, title=None):
        self.content = content
        self.fn = fn if fn is not None else _update_template
        self.title = title if title is not None else 'Action'

    def __repr__(self):
        return f'<Action title={self.title}>'

    def execute(self, fact, *args):
        # logger.debug(f'Execute with {[*args]}')
        args_list = [*args]

        if self.content is not None:
            args_list.insert(1, self.content)

        result = self.fn(fact, *args_list)
        return result


def _update_template(fact, *args):
    return_value = args[0]
    return_value.update(args[1])
    return return_value


def update_list_template(fact, *args):
    list_name, item_index, update_value = args[1]
    return_value = args[0]

    if item_index is None:
        structure = return_value.get(list_name, None)
        if structure is not None:
            for idx, pars in structure.items():
                pars.update(update_value)
    else:
        return_value[list_name][item_index].update(update_value)
    return return_value


class Rule:
    def __init__(self, title: str, conditions: list, actions: list, on_true=None):
        self.title = title
        self.conditions = conditions
        self.actions = actions
        self.on_true = on_true if on_true is not None else 0

    def __repr__(self):
        return f'<Rule title={self.title}>'

    def add_condition(self, condition):
        self.conditions.append(condition)

    def add_action(self, action):
        self.actions.append(action)

    def evaluate(self, fact, *args):
        # logger.debug(f'Evaluate with: {[*args]}')
        return_value = args[0]
        results = [condition.evaluate(fact, *args)
                   for condition in self.conditions]

        result = all(results)

        if result:
            logger.info(f'Rule {self.title} is True.')
            for action in self.actions:
                return_value = action.execute(fact, *args)

            return return_value

        return return_value


class RuleGroup:
    def __init__(self, title: str, rules=None):
        self.title = title
        self.rules = rules

    def add_rule(self, rule):
        self.rules.append(rule)
