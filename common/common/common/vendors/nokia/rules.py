
def lnrelgnbcell_nrcellid(mrbts_id, cell_id):
    binary_mrbts_id = bin(int(mrbts_id))
    binary_cell_id = bin(int(cell_id))

    int_of_binary_mrbts_id = int(_binary_as_str(binary_mrbts_id))
    int_of_binary_cell_id = int(_binary_as_str(binary_cell_id))

    combined_str = f'{int_of_binary_mrbts_id}{int_of_binary_cell_id}'

    nrcellid = int(combined_str, 2)

    return nrcellid


def _binary_as_str(binary):
    return binary.strip('0b')
