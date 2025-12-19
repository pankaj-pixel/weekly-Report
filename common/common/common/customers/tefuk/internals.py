import logging
from typing import Callable

SERVICE = 'tefuk'
logger = logging.getLogger(SERVICE)


def parse_parameter_string(parameter: str) -> tuple:
    parts = parameter.split('.')
    keys = (None,)*4

    if len(parts) == 2:
        class_abbr, abbr_name = parts
        keys = (class_abbr, None, None, abbr_name)
    elif len(parts) == 3:
        class_abbr, list_name, item_index = parts
        keys = (class_abbr, list_name, item_index, None)
    elif len(parts) == 4:
        class_abbr, list_name, item_index, abbr_name = parts
        keys = (class_abbr, list_name, item_index, abbr_name)

    return keys


def search_par_in_templates(templates: list, fully_qualified_paramater: str):
    class_abbr, list_name, item_index, abbr_name = parse_parameter_string(
        fully_qualified_paramater)

    target_classes = [
        template for template in templates
        if template['class_abbr'] == class_abbr
    ]

    parameters = [
        template['data'] for template in target_classes
        if abbr_name in template['data'] or list_name in template['data']
    ]

    if len(target_classes) == 0:
        logger.warning(f'No templates match for {class_abbr}!')
        return False

    if len(parameters) == 0:
        logger.warning(f'No parameters match for {fully_qualified_paramater}!')
        return False

    logger.info(
        f'Searching {fully_qualified_paramater}: '
        f'{class_abbr}, {list_name}, {item_index}, {abbr_name}'
    )

    logger.debug(f'PAR_SET: {parameters}')
    for parameter_set in parameters:
        value = parameter_set.get(abbr_name, None)

        if value is not None:
            logger.info(
                f'Found {fully_qualified_paramater} = {value}')
            return value
        else:
            return search_list_par(parameter_set, class_abbr, list_name,
                                   item_index, abbr_name)

    logger.warning(f'No match for {fully_qualified_paramater}')
    return False


def search_list_par(parameter_set: dict, class_abbr: str, list_name: str,
                    item_index: str, abbr_name: str):
    list_par = parameter_set.get(list_name, None)

    logger.debug(f'Searching list parameter: {list_par}')

    if isinstance(list_par, list):
        value = list_par[int(item_index)]
    elif isinstance(list_par, dict):
        value = list_par.get(item_index, {}).get(abbr_name, False)
    else:
        value = False

    logger.debug(f'Found list value: {value}')

    return value


def compare_parameter_data(parameter_set_a: dict, parameter_set_b: dict):

    simple_a = comparison_set(parameter_set_a, is_simple)
    simple_b = comparison_set(parameter_set_b, is_simple)
    simple_diff = compare_simple(simple_a, simple_b)

    structured_a = comparison_set(parameter_set_a, is_structured)
    structured_b = comparison_set(parameter_set_b, is_structured)
    structured_diff = compare_structured(structured_a, structured_b)

    scalar_a = comparison_set(parameter_set_a, is_scalar)
    scalar_b = comparison_set(parameter_set_b, is_scalar)
    scalar_diff = compare_scalar(scalar_a, scalar_b)

    missing = [
        *simple_diff['missing'],
        *structured_diff['missing'],
        *scalar_diff['missing']
    ]

    additional = [
        *simple_diff['additional'],
        *structured_diff['additional'],
        *scalar_diff['additional']
    ]

    different = [
        *simple_diff['different'],
        *structured_diff['different'],
        *scalar_diff['different']
    ]

    return {
        'missing': sorted(missing),
        'additional': sorted(additional),
        'different': sorted(different)
    }


def comparison_set(parameter_set: dict, condition_fn: Callable):
    return {
        abbr_name: value
        for abbr_name, value in parameter_set.items()
        if condition_fn(value)
    }


def compare_simple(set_a, set_b):

    missing = missing_parameters(set_a, set_b)
    additional = additional_parameters(set_a, set_b)
    different = different_parameters(set_a, set_b)

    return {
        'missing': sorted(missing),
        'additional': sorted(additional),
        'different': sorted(different)
    }


def compare_structured(set_a, set_b):

    missing = missing_parameters(set_a, set_b)
    additional = additional_parameters(set_a, set_b)
    differences = different_parameters(set_a, set_b)
    different = []

    for parameter in differences:
        list_par_abbr_name, value_a, value_b = parameter
        missing_items = missing_parameters(value_a, value_b)
        additional_items = additional_parameters(value_a, value_b)
        different_items = different_parameters(value_a, value_b)

        missing_items = [
            ('.'.join([list_par_abbr_name, item[0]]), item[1], item[2])
            for item in missing_items
        ]

        additional_items = [
            ('.'.join([list_par_abbr_name, item[0]]), item[1], item[2])
            for item in additional_items
        ]

        missing.extend(missing_items)
        additional.extend(additional_items)

        for item in different_items:
            item_id, item_set_a, item_set_b = item
            missing_pars = missing_parameters(item_set_a, item_set_b)
            additional_pars = additional_parameters(item_set_a, item_set_b)
            different_pars = different_parameters(item_set_a, item_set_b)

            missing_pars = [
                ('.'.join([list_par_abbr_name, item_id, par[0]]), par[1], par[2])
                for par in missing_pars
            ]

            additional_pars = [
                ('.'.join([list_par_abbr_name, item_id, par[0]]), par[1], par[2])
                for par in additional_pars
            ]

            different_pars = [
                ('.'.join([list_par_abbr_name, item_id, par[0]]), par[1], par[2])
                for par in different_pars
            ]

            missing.extend(missing_pars)
            additional.extend(additional_pars)
            different.extend(different_pars)

    return {
        'missing': sorted(missing),
        'additional': sorted(additional),
        'different': sorted(different)
    }


def compare_scalar(set_a, set_b):
    missing = missing_parameters(set_a, set_b)
    additional = additional_parameters(set_a, set_b)
    different = different_parameters(set_a, set_b)

    missing_from_list = [
        (f'{abbr_name}[{index}]', None, None)
        for abbr_name, list_a, list_b in different
        for index, _ in enumerate(list_b)
        if index not in [index for index, _ in enumerate(list_a)]
    ]

    additional_in_list = [
        (f'{abbr_name}[{index}]', None, None)
        for abbr_name, list_a, list_b in different
        for index, _ in enumerate(list_a)
        if index not in [index for index, _ in enumerate(list_b)]
    ]

    different_in_list = [
        (f'{abbr_name}[{index}]', val_a, list_b[index])
        for abbr_name, list_a, list_b in different
        for index, val_a in enumerate(list_a)
        if len(list_a) == len(list_b)
        and val_a != list_b[index]
    ]

    missing.extend(missing_from_list)
    additional.extend(additional_in_list)
    different = different_in_list

    return {
        'missing': sorted(missing),
        'additional': sorted(additional),
        'different': sorted(different)
    }


def is_simple(_value):
    return all([
        not isinstance(_value, list),
        not isinstance(_value, dict)
    ])


def is_structured(_value):
    return isinstance(_value, dict)


def is_scalar(_value):
    return isinstance(_value, list)


def missing_parameters(set_a, set_b):
    return [
        (x, None, None)
        for x in set(set_b.keys()).difference(set(set_a.keys()))
    ]


def additional_parameters(set_a, set_b):
    return [
        (x, None, None)
        for x in set(set_a.keys()).difference(set(set_b.keys()))
    ]


def different_parameters(set_a, set_b):
    same_keys = set(set_a).intersection(set(set_b))
    return [
        (key, set_a[key], set_b[key])
        for key in set_a if key in same_keys
        and set_a[key] != set_b[key]
    ]
