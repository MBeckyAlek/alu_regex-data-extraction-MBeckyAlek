# Simple Regex Data Extractor

This is a simple Python code that extracts emails, phone numbers, currency and URLs in texts using regex expressions.
## What It Does

This program can find:
- 📧 **Emails** like `user@example.com`
- 🌐 **URLs** like `https://www.google.com`
- 📞 **Phone numbers** like `(555) 123-4567`
- 💰 **Currency** like `$29.99`

## How to Run

```bash
python3 regex_extractor.py
```

## How to Use

When you run the program, you'll see a menu:

```
=== SIMPLE REGEX DATA EXTRACTOR ===
1) Run built-in tests
2) Paste text to extract
3) Validate a single value
4) Quit

Choose (1-4):
```

### Option 1: See It Work
Choose `1` to see the program work with example data. No setup needed!

### Option 2: Test Your Own Text
Choose `2` and paste any text:
```
Paste text: Contact me at john@email.com or call (555) 999-8888. Cost is $49.99
```

### Option 3: Check If Something Is Valid
Choose `3` to validate individual items:
```
Validate which type? (email/url/phone/currency): email
Enter value: user@test.com
user@test.com -> VALID
```

## Examples

### Input Text:
```
Hi! Email me at john.doe@example.com or visit https://www.mysite.com
Call us at (555) 123-4567 or +254796902774
Our service costs $29.99 for basic and $1,299.00 for premium
```

### Output:
```
📧 Emails found: ['john.doe@example.com']
🌐 URLs found: ['https://www.mysite.com']
📞 Phone numbers found: ['(555) 123-4567', '+254796902774']
💰 Currency found: ['$29.99', '$1,299.00']
```

## What Formats It Recognizes

### Emails
- `user@example.com`
- `firstname.lastname@company.co.uk`

### URLs
- `https://www.example.com`
- `http://subdomain.example.org/page`

### Phone Numbers
- `(555) 123-4567`
- `123-456-7890`
- `123.456.7890`
- `+254796902774` (international)

### Currency
- `$19.99`
- `$1,234.56`

## Files

- `regex_extractor.py` - Main program file
- `README.md` - This file

## Requirements

- Python 3
- No extra packages needed (uses built-in `re` module)

## ALU Project Requirements Met

✅ Extracts 4 out of 8 required data types  
✅ Uses regex patterns correctly  
✅ Has validation functions  
✅ Handles different input formats  
✅ Shows clear output with examples  
✅ Includes edge case handling

## Author

**Your Name** - MBeckyAlek
Full Stack Developer Program
