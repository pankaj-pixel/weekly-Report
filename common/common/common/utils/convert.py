import datetime


def binary_str(value):
    return bin(value)[2:]


def bits_set(value):
    on_bits = [x for x in value if x == '1']
    return len(on_bits)


def on_bits(value):
    v = int(value)
    s = binary_str(v)
    return bits_set(s)


def epoch_to_db_timestamp(seconds=None, milliseconds=None):
    if milliseconds is not None:
        return datetime.datetime.fromtimestamp(milliseconds/1000)
    if seconds is not None:
        return datetime.datetime.fromtimestamp(seconds)
    return datetime.datetime.fromtimestamp(0)
