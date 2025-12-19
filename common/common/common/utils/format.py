"""Module with useful formatting utilities

"""
import datetime
import json
import logging

logger = logging.getLogger()


def pretty_sorted_json(obj):
    """Returns a pretty, sorted json string.

    Args:
        obj (object): object to encode as JSON
    Returns:
        str: a pretty, sorted JSON string
    """
    return json.JSONEncoder(
        sort_keys=True,
        indent='\t',
        ensure_ascii=True
    ).encode(obj)


def iso_format_time(time=None, sep='T', timespec='milliseconds'):
    """Returns an ISO 8601 format timestamp string.

    Returns an ISO 8601 format timestamp string for the given time, or for the
    current time if no time is given.

    e.g. 2021-11-01T12:04:15.947

    Args:
        time (datetime.datetime): a datetime object
        sep (str): separator string
        timespec (str): the timespec for the returned timestamp string
    Returns:
        str: ISO format timestamp string
    """
    if time is None:
        time = datetime.datetime.now()
    return time.isoformat(sep=sep, timespec=timespec)


def week_number(time=None):
    """Returns ISO week number.

    Returns the ISO week number (calendar 'week of the year') for the given
    time, or for the current time if no time is given.

    Args:
        time (datetime.datetime): a datetime object
    Returns:
        int: week of the year
    """
    if time is None:
        time = datetime.datetime.now()
    return datetime.date(
        int(time.strftime('%Y')),
        int(time.strftime('%-m')),
        int(time.strftime('%-d'))
    ).isocalendar()[1]


def year(time=None):
    """Returns ISO year.

    Returns the ISO year for the given time, or for the current time if no time
    is given.

    Args:
        time (datetime.datetime): a datetime object
    Returns:
        int: year
    """
    if time is None:
        time = datetime.datetime.now()
    return datetime.date(
        int(time.strftime('%Y')),
        int(time.strftime('%-m')),
        int(time.strftime('%-d'))
    ).isocalendar()[0]


def quoted(s):
    """Returns a quoted string.

    Returns the given string within "quotes".

    Args:
        s (str): a string
    Returns:
        str: input string within quotes
    """
    return '"{}"'.format(s)


def apostrophed(s):
    """Returns an apostrophe enclosed string.

    Returns the given string within 'apostrophes'.

    Args:
        s (str): a string
    Returns:
        str: input string within apostrophes
    """
    return '\'{}\''.format(s)


def replace_space(s, replacement='_'):
    """Returns a string with spaces replaceed.

    Returns the given string with spaces replaced by the given replacement.

    Args:
        s (str): a string
        replacement (str): replacement string
    Returns:
        str: s.replace(' ', replacement)
    """
    return s.replace(' ', replacement)


def xml_indent(elem, level=0, more_sibs=False):
    """Returns a XML element with indentation.

    Returns a XML string for the given input with indentation.

    Args:
        elem (Element): an ETree.Element
        level (int): starting level for the XML element's indentation
        more_sibs (bool): flag to indicate if the elem has further siblings
    Returns:
        Element: input element with indentation
    """
    i = "\n"
    if level:
        i += (level - 1) * '  '
    num_kids = len(elem)
    if num_kids:
        if not elem.text or not elem.text.strip():
            elem.text = i + "  "
            if level:
                elem.text += '  '
        count = 0
        for kid in elem:
            xml_indent(kid, level + 1, count < num_kids - 1)
            count += 1
        if not elem.tail or not elem.tail.strip():
            elem.tail = i
            if more_sibs:
                elem.tail += '  '
    else:
        if level and (not elem.tail or not elem.tail.strip()):
            elem.tail = i
            if more_sibs:
                elem.tail += '  '
    return elem


def replace_placeholder(text, key, value, placeholder='${{{key}}}'):
    new = str(value)
    old = placeholder.format(key=key)
    logger.info(f'Replacing {old} ==> {new}')
    return text.replace(old, new)
