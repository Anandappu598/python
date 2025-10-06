nested_dict = {
    'dict1': {'foo': 1, 'bar': 2},
    'dict2': {'baz': 3, 'qux': 4}
}

for outer_key, inner_dict in nested_dict.items():
    for inner_key, value in inner_dict.items():
        if value == a:  # Check for a specific key
            print(f"Found '3' in {outer_key} with value {value}")
