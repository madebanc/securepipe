#!/usr/bin/env python3
"""
Secret Scanner - Detects hardcoded credentials in code
Developer: OYANOGBEZINA DANIEL
"""

import re
import os
import sys
import json
from pathlib import Path

class SecretScanner:
    
    # Regex patterns for common secrets
    PATTERNS = {
        'aws_key': r'AKIA[0-9A-Z]{16}',
        'aws_secret': r'aws_secret[\'"\s]*[:=][\'"\s]*[A-Za-z0-9/+=]{40}',
        'api_key': r'api[_-]?key[\'"\s]*[:=][\'"\s]*[\'"][a-zA-Z0-9]{32,}[\'"]',
        'password': r'password[\'"\s]*[:=][\'"\s]*[\'"][^\'"\s]{8,}[\'"]',
        'private_key': r'-----BEGIN (RSA|EC|OPENSSH) PRIVATE KEY-----',
        'github_token': r'gh[pousr]_[A-Za-z0-9_]{36,}',
        'slack_token': r'xox[baprs]-[0-9]{10,12}-[0-9]{10,12}-[a-zA-Z0-9]{24,}',
        'generic_secret': r'(secret|token|key)[\'"\s]*[:=][\'"\s]*[\'"][a-zA-Z0-9]{16,}[\'"]'
    }
    
    def __init__(self, directory='.'):
        self.directory = directory
        self.findings = []
    
    def scan_file(self, filepath):
        """Scan a single file for secrets"""
        try:
            with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                
            for secret_type, pattern in self.PATTERNS.items():
                matches = re.finditer(pattern, content, re.IGNORECASE)
                for match in matches:
                    # Get line number
                    line_num = content[:match.start()].count('\n') + 1
                    
                    self.findings.append({
                        'file': str(filepath),
                        'line': line_num,
                        'type': secret_type,
                        'match': match.group()[:50] + '...',  # Truncate for safety
                        'severity': 'CRITICAL'
                    })
        except Exception as e:
            print(f"Error scanning {filepath}: {e}")
    
    def scan_directory(self):
        """Recursively scan directory"""
        exclude_dirs = {'.git', 'venv', 'node_modules', '__pycache__'}
        
        for root, dirs, files in os.walk(self.directory):
            # Remove excluded directories
            dirs[:] = [d for d in dirs if d not in exclude_dirs]
            
            for file in files:
                # Only scan code files
                if file.endswith(('.py', '.js', '.java', '.go', '.rb', '.php', 
                                '.yml', '.yaml', '.json', '.xml', '.env')):
                    filepath = Path(root) / file
                    self.scan_file(filepath)
    
    def generate_report(self):
        """Generate scan report"""
        print("\n" + "="*60)
        print("🔐 SECRET SCANNER RESULTS")
        print("="*60)
        
        if not self.findings:
            print("✅ No secrets detected!")
            return 0
        
        print(f"\n❌ Found {len(self.findings)} potential secrets:\n")
        
        for finding in self.findings:
            print(f"File: {finding['file']}")
            print(f"Line: {finding['line']}")
            print(f"Type: {finding['type']}")
            print(f"Severity: {finding['severity']}")
            print(f"Match: {finding['match']}")
            print("-" * 60)
        
        # Save JSON report
        report_file = 'reports/secrets-report.json'
        os.makedirs('reports', exist_ok=True)
        with open(report_file, 'w') as f:
            json.dump({
                'total_secrets': len(self.findings),
                'findings': self.findings
            }, f, indent=2)
        
        print(f"\n📊 Report saved to: {report_file}")
        
        return len(self.findings)

def main():
    scanner = SecretScanner('.')
    scanner.scan_directory()
    num_secrets = scanner.generate_report()
    
    # Exit with error code if secrets found
    sys.exit(1 if num_secrets > 0 else 0)

if __name__ == '__main__':
    main()
