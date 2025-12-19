import math


def multiply(value, factor):
    return math.trunc(value * factor)


def addition(value, additional):
    return value + additional


def ui_x2(ui):
    return multiply(ui, 2)


def ui_x20(ui):
    return multiply(ui, 20)


def ui_x10(ui):
    return multiply(ui, 10)


def ui_x100(ui):
    return multiply(ui, 100)


def ui_x1000(ui):
    return multiply(ui, 1000)


def ui_add115(ui):
    return addition(ui, 115)


def ui_add140(ui):
    return addition(ui, 140)


def ui_add24_x2(ui):
    return multiply(addition(ui, 24), 2)


def ui_add20_x2(ui):
    return multiply(addition(ui, 20), 2)


'''

"= UI_value * 40"
"= UI_value * 100"
"= UI_value * 4"
        "= UI_value + 140"
"= UI_value * 10000"
"= UI_value * 1000"
"= UI_value / 10"
        "= (UI_value + 24) * 2"
"= UI_value * 5"
"= UI_value * 20"
"= UI_value - 1"
        "= (UI_value + 20) * 2"
        "= UI_value + 115"
"= UI_value / 100"
        "= UI_value * 2"

"= UI_value / 8 * 100"
"= UI_value + 156"
        "= UI_value * 10"
"= UI_value + 110"
"= UI_value / 2"
"= - UI_value * 2"
"= (UI_value + 180) * 10"
"= UI_value"
"= UI_value * 8"

'''
