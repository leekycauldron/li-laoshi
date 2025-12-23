def extract_strict_set(file_path="EAS100.txt"):
    """
    Extract strict set from vocabulary list.
    
    Reads the vocabulary file and outputs a dictionary where:
    - Key: Column 1 (Chinese characters)
    - Value: Column 2 (Pinyin/translation)
    
    Args:
        file_path: Path to the vocabulary file (default: "EAS100.txt")
    
    Returns:
        Dictionary with column 1 as keys and column 2 as values
    """
    vocab_dict = {}
    
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            # Skip header lines and empty lines
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            
            # Split by tab
            parts = line.split('\t')
            if len(parts) >= 2:
                chinese_char = parts[0].strip()
                pinyin_translation = parts[1].strip()
                vocab_dict[chinese_char] = pinyin_translation
    
    return vocab_dict


def extract_focus_subset(tag, file_path="EAS100.txt"):
    """
    Extract focus subset from vocabulary list filtered by tag.
    
    Reads the vocabulary file and outputs a dictionary where:
    - Key: Column 1 (Chinese characters)
    - Value: Column 2 (Pinyin/translation)
    - Only includes entries where Column 3 matches the tag argument
    
    Args:
        tag: Tag to filter by (e.g., "L2", "L3", "L4")
        file_path: Path to the vocabulary file (default: "EAS100.txt")
    
    Returns:
        Dictionary with column 1 as keys and column 2 as values,
        filtered by the specified tag
    """
    vocab_dict = {}
    
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            # Skip header lines and empty lines
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            
            # Split by tab
            parts = line.split('\t')
            if len(parts) >= 3:
                entry_tag = parts[2].strip()
                # Check if tag matches
                if entry_tag == tag:
                    chinese_char = parts[0].strip()
                    pinyin_translation = parts[1].strip()
                    vocab_dict[chinese_char] = pinyin_translation
    
    return vocab_dict

