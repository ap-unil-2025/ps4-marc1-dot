"""
Problem 4: Data Persistence with JSON
Learn to use Python modules (imports) and save data to files using JSON.
"""

import json
# Note: json is a built-in Python module for working with JSON data


def save_to_json(data, filename):
    """
    Save data to a JSON file.

    Args:
        data: Python data structure (list, dict, etc.)
        filename (str): Name of file to save to

    Returns:
        bool: True if successful, False if error occurred

    Example:
        >>> data = {'name': 'Alice', 'age': 25}
        >>> save_to_json(data, 'test.json')
        True
    """
    try:
        # Ouvre le fichier en mode écriture ('w')
        with open(filename, 'w') as f:
            # Écrit les données dans le fichier au format JSON
            json.dump(data, f, indent=2)  # indent=2 pour un format lisible
        return True  # Succès
    except Exception as e:
        # En cas d'erreur, on peut afficher l'erreur (optionnel)
        # print(f"Erreur lors de l'enregistrement : {e}")
        return False  # Retourne False si échec


def load_from_json(filename):
    """
    Load data from a JSON file.

    Args:
        filename (str): Name of file to load from

    Returns:
        Data from file if successful, None if error occurred

    Example:
        >>> data = load_from_json('test.json')
        >>> data
        {'name': 'Alice', 'age': 25}
    """
    try:
        # Ouvre le fichier en lecture ('r')
        with open(filename, 'r') as f:
            # Lit et convertit le contenu JSON en structure Python
            data = json.load(f)
        return data  # Retourne les données
    except Exception as e:
        # En cas d'erreur (fichier manquant, JSON mal formé, etc.), retourne None
        # print(f"Erreur lors du chargement : {e}")  # optionnel pour debug
        return None


def save_contacts_to_file(contacts, filename="contacts.json"):
    """
    Save a list of contacts to a JSON file.

    Args:
        contacts (list): List of contact dictionaries
        filename (str): File to save to (default: contacts.json)

    Returns:
        bool: True if successful, False otherwise
    """
    try:
        # Appelle la fonction save_to_json pour écrire la liste de contacts dans le fichier
        # save_to_json s'occupe de convertir la liste en JSON et de gérer l'ouverture du fichier
        return save_to_json(contacts, filename)
    except Exception as e:
        # Si une erreur se produit (ex: permissions, fichier inaccessible), l'affiche
        print(f"Error saving contacts: {e}")
        # Retourne False pour indiquer que la sauvegarde a échoué
        return False


def load_contacts_from_file(filename="contacts.json"):
    """
    Load contacts from a JSON file.

    Args:
        filename (str): File to load from (default: contacts.json)

    Returns:
        list: List of contacts, or empty list if file doesn't exist
    """
    try:
        # Appelle la fonction load_from_json pour lire les données depuis le fichier
        contacts = load_from_json(filename)
        
        # Si le fichier n'existe pas ou est vide, load_from_json renvoie None
        # On retourne alors une liste vide pour éviter des erreurs plus loin
        if contacts is None:
            return []
        
        # Sinon, retourne la liste de contacts chargée
        return contacts

    except Exception as e:
        # Si une erreur se produit (ex: permissions, fichier corrompu), l'affiche
        print(f"Error loading contacts: {e}")
        # Retourne une liste vide pour que le programme puisse continuer à fonctionner
        return []


def append_contact_to_file(contact, filename="contacts.json"):
    """
    Load existing contacts, add a new contact, and save back to file.

    Args:
        contact (dict): Contact dictionary to add
        filename (str): File to use

    Returns:
        bool: True if successful
    """
    try:
        # 1. Charger les contacts existants depuis le fichier
        contacts = load_contacts_from_file(filename)
        
        # 2. Ajouter le nouveau contact à la liste
        contacts.append(contact)
        
        # 3. Sauvegarder la liste mise à jour dans le fichier
        success = save_contacts_to_file(contacts, filename)
        
        # Retourner True si la sauvegarde a réussi
        return success

    except Exception as e:
        # Si une erreur se produit, afficher le message d'erreur
        print(f"Error appending contact: {e}")
        # Retourner False pour indiquer l'échec
        return False


def backup_file(source_filename, backup_filename):
    """
    Create a backup copy of a file.

    Args:
        source_filename (str): Original file
        backup_filename (str): Backup file name

    Returns:
        bool: True if successful
    """
    try:
        # 1. Charger les données depuis le fichier source
        data = load_from_json(source_filename)
        
        # 2. Vérifier si le fichier source existe et contient des données
        if data is None:
            print(f"No data found in {source_filename}")
            return False
        
        # 3. Sauvegarder les données dans le fichier de backup
        success = save_to_json(data, backup_filename)
        
        # 4. Retourner True si la sauvegarde a réussi
        return success

    except Exception as e:
        # En cas d'erreur, afficher le message et retourner False
        print(f"Error creating backup: {e}")
        return False


def get_file_stats(filename):
    """
    Get statistics about a JSON file.

    Args:
        filename (str): File to analyze

    Returns:
        dict or None: Dictionary with keys:
            - 'exists': bool
            - 'type': 'list' or 'dict' or 'other'
            - 'count': number of items (if list) or keys (if dict)
            - 'size_bytes': file size in bytes

    Example:
        >>> get_file_stats('contacts.json')
        {'exists': True, 'type': 'list', 'count': 5, 'size_bytes': 1234}
    """
    # TODO: Implement this function
    # Use os.path.exists() and os.path.getsize() (need to import os)
    # Load the JSON data and determine its type
    import os

    # Check if file exists
    # Get file size
    # Load data and check type
    # Return statistics dictionary
    pass


def merge_json_files(file1, file2, output_file):
    """
    Merge two JSON files containing lists.

    Args:
        file1 (str): First file
        file2 (str): Second file
        output_file (str): Output file

    Returns:
        bool: True if successful

    Example:
        If file1.json has [1, 2, 3] and file2.json has [4, 5],
        output_file.json will have [1, 2, 3, 4, 5]
    """
    # TODO: Implement this function
    # Steps:
    # 1. Load data from both files
    # 2. If both are lists, combine them
    # 3. Save combined list to output_file
    # 4. Handle cases where files might not exist
    pass


def search_json_file(filename, key, value):
    """
    Search a JSON file (containing a list of dicts) for items matching a key-value pair.

    Args:
        filename (str): JSON file to search
        key (str): Key to search for
        value: Value to match

    Returns:
        list: List of matching items

    Example:
        If file has [{'name': 'Alice', 'age': 25}, {'name': 'Bob', 'age': 30}]
        search_json_file('data.json', 'name', 'Alice')
        returns [{'name': 'Alice', 'age': 25}]
    """
    # TODO: Implement this function
    # Load data and filter items where item[key] == value
    pass


# Test cases
if __name__ == "__main__":
    print("Testing JSON File Operations...")
    print("-" * 50)

    # Test 1: save_to_json and load_from_json
    print("Test 1: save_to_json and load_from_json")
    test_data = {'name': 'Alice', 'age': 25, 'city': 'Paris'}
    save_to_json(test_data, 'test_data.json')
    loaded_data = load_from_json('test_data.json')
    print(f"Saved and loaded: {loaded_data}")
    assert loaded_data == test_data
    print("✓ Passed\n")

    # Test 2: save_contacts_to_file and load_contacts_from_file
    print("Test 2: save and load contacts")
    contacts = [
        {'name': 'Alice', 'phone': '555-0001', 'email': 'alice@email.com'},
        {'name': 'Bob', 'phone': '555-0002', 'email': 'bob@email.com'}
    ]
    save_contacts_to_file(contacts, 'test_contacts.json')
    loaded_contacts = load_contacts_from_file('test_contacts.json')
    print(f"Loaded {len(loaded_contacts)} contacts")
    assert len(loaded_contacts) == 2
    assert loaded_contacts[0]['name'] == 'Alice'
    print("✓ Passed\n")

    # Test 3: append_contact_to_file
    print("Test 3: append_contact_to_file")
    new_contact = {'name': 'Charlie', 'phone': '555-0003', 'email': 'charlie@email.com'}
    append_contact_to_file(new_contact, 'test_contacts.json')
    contacts = load_contacts_from_file('test_contacts.json')
    print(f"After append: {len(contacts)} contacts")
    assert len(contacts) == 3
    print("✓ Passed\n")

    # Test 4: backup_file
    print("Test 4: backup_file")
    backup_file('test_contacts.json', 'test_contacts_backup.json')
    backup_data = load_from_json('test_contacts_backup.json')
    print(f"Backup created with {len(backup_data)} items")
    assert len(backup_data) == 3
    print("✓ Passed\n")

    # Test 5: get_file_stats
    print("Test 5: get_file_stats")
    stats = get_file_stats('test_contacts.json')
    print(f"File stats: {stats}")
    assert stats is not None
    assert stats['exists'] == True
    assert stats['type'] == 'list'
    assert stats['count'] == 3
    print("✓ Passed\n")

    # Test 6: merge_json_files
    print("Test 6: merge_json_files")
    list1 = [1, 2, 3]
    list2 = [4, 5, 6]
    save_to_json(list1, 'list1.json')
    save_to_json(list2, 'list2.json')
    merge_json_files('list1.json', 'list2.json', 'merged.json')
    merged = load_from_json('merged.json')
    print(f"Merged list: {merged}")
    assert merged == [1, 2, 3, 4, 5, 6]
    print("✓ Passed\n")

    # Test 7: search_json_file
    print("Test 7: search_json_file")
    results = search_json_file('test_contacts.json', 'name', 'Alice')
    print(f"Search results: {results}")
    assert len(results) == 1
    assert results[0]['name'] == 'Alice'
    print("✓ Passed\n")

    # Cleanup
    print("Cleaning up test files...")
    import os
    for file in ['test_data.json', 'test_contacts.json', 'test_contacts_backup.json',
                 'list1.json', 'list2.json', 'merged.json']:
        if os.path.exists(file):
            os.remove(file)
    print("✓ Cleaned up\n")

    print("=" * 50)
    print("All tests passed! You've mastered JSON file operations!")
