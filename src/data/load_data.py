def load_data(file_path):
    """
    Load data from the specified file path.

    Parameters:
    file_path (str): The path to the data file.

    Returns:
    data (list): A list of data records loaded from the file.
    """
    data = []
    try:
        with open(file_path, 'r') as file:
            for line in file:
                data.append(line.strip())
    except Exception as e:
        print(f"Error loading data: {e}")
    
    return data

def preprocess_data(raw_data):
    """
    Preprocess the raw data.

    Parameters:
    raw_data (list): A list of raw data records.

    Returns:
    processed_data (list): A list of processed data records.
    """
    processed_data = []
    for record in raw_data:
        # Example preprocessing step: convert to lowercase
        processed_data.append(record.lower())
    
    return processed_data

if __name__ == "__main__":
    # Example usage
    raw_data = load_data('path/to/data/file.txt')
    processed_data = preprocess_data(raw_data)
    print(processed_data)