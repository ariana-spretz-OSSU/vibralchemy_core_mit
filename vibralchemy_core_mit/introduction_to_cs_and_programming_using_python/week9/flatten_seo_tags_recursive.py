"""
Design a recursive function that takes a complex nested list of YouTube SEO control tags 
(with sublists inside) and automatically flattens and cleans it into a single, 
clean linear array. Map your lab in Git.
"""
def clean_single_tag(raw_tag):
    raw_str_tag = str(raw_tag)
    strip_str = raw_str_tag.strip()
    cleaned_string = strip_str.lower()
    return cleaned_string

def flatten_and_clean_tags(raw_seo_tags):
    clean_tags = []
    
    for seo_tag in raw_seo_tags:
        if isinstance(seo_tag, list):
            clean_tags.extend(flatten_and_clean_tags(seo_tag))
        else:
            tag = clean_single_tag(seo_tag)
            if tag:
                clean_tags.append(tag)
                
    return clean_tags

def run_seo_tag_cleaner():
    raw_seo_tags = [
    "  528Hz ",
    ["COSMIC HEALING", "  miracle tone  ", [" theta waves ", "DEEP SLEEP", "   "]],
    "432Hz",
    ["  Pythagorean Tuning", ["alpha waves", ["  crown chakra  ", "963Hz"]]],
    "  meditation music  "
    ]
    tags = flatten_and_clean_tags(raw_seo_tags)
    print(f'List of dirty SEO tags: {raw_seo_tags} before cleaning.')
    print(f'List of cleaned SEO tags: {tags} after cleaning.')

run_seo_tag_cleaner()


"""
Output:
List of dirty SEO tags: ['  528Hz ', ['COSMIC HEALING', '  miracle tone  ', [' theta waves ', 'DEEP SLEEP', '   ']], '432Hz', ['  Pythagorean Tuning', ['alpha waves', ['  crown chakra  ', '963Hz']]], '  meditation music  '] before cleaning.
List of cleaned SEO tags: ['528hz', 'cosmic healing', 'miracle tone', 'theta waves', 'deep sleep', '432hz', 'pythagorean tuning', 'alpha waves', 'crown chakra', '963hz', 'meditation music'] after cleaning.
"""

# docs: add PEP 257 docstrings to audio filter functions
