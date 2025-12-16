def check_alert(z, threshold):
    if abs(z) > threshold:
        return True
    return False
