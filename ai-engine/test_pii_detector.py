
from detectors.pii_detector import detect_pii

sample_text = """
Name: Archana
Email: archana@example.com
Phone: 9876543210
Aadhaar: 1234 5678 9012
PAN: ABCDE1234F
IP Address: 192.168.1.10
Account Number: 123456789012
DOB: 15/08/2005
"""

results = detect_pii(sample_text)

for item in results:
    print(item)
