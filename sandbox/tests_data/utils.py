

def positive_temperatures(temperatures):

    # utilise un mask pour filtrer les températures positives 
    mask = temperatures > 0
    
    return temperatures[mask]