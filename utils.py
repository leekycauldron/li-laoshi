def load_system_prompt(file_path="sys_prompt.txt"):
    """Load the system prompt template from a file."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


def format_system_prompt(strict_word_set, focus_sub_set, prompt_template=None, student_name="Bryson"):
    """
    Format the system prompt template with word sets.
    
    Args:
        strict_word_set: List or string of words for the strict set
        focus_sub_set: List or string of words for the focus sub-set
        prompt_template: Optional template string. If None, loads from sys_prompt.txt
    
    Returns:
        Formatted system prompt string
    """
    if prompt_template is None:
        prompt_template = load_system_prompt()
    
    # Convert lists to formatted strings if needed
    if isinstance(strict_word_set, list):
        strict_word_set = ', '.join(strict_word_set)
    if isinstance(focus_sub_set, list):
        focus_sub_set = ', '.join(focus_sub_set)
    
    return prompt_template.format(
        strict_word_set=strict_word_set,
        focus_sub_set=focus_sub_set,
        student_name=student_name
    )

