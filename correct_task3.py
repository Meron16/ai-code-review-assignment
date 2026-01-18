def average_valid_measurements(values):
    """
    Calculates the average of valid measurements by ignoring None values
    and averaging only the remaining numeric values.
    
    Args:
        values: List of values that may include None or numeric types.
    
    Returns:
        float: Average of valid (non-None) measurements.
    
    Raises:
        ValueError: If there are no valid (non-None) measurements to average.
    """
    if not isinstance(values, list):
        raise TypeError("Input must be a list")
    
    total = 0
    count = 0
    
    for v in values:
        if v is not None:
            try:
                total += float(v)
                count += 1
            except (ValueError, TypeError):
                # Skip values that cannot be converted to float
                continue
    
    if count == 0:
        raise ValueError("Cannot calculate average: no valid measurements found")
    
    return total / count
