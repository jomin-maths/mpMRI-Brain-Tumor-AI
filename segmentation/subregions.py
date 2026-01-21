def get_subregions(seg):
    ET = seg == 4
    TC = (seg == 1) | (seg == 4)
    WT = seg > 0
    return ET, TC, WT

