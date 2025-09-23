import re

# regex patterns for common validations
patterns = {
email: r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'
phone: - '(?:+?\d{1,3}[-.\s]?)?(?:?\d{2,4}?[-.\s]?)?\d{3,4}[-.\s]?\d{3,4}'
url: r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
time: r'([01]?[0-9]|2[0-3]):[0-5][0-9]'
date: r'\b\d{4}[-/]\d{1,2}[-

}

