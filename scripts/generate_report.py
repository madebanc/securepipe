#!/usr/bin/env python3
"""
Security Report Generator
Developer: OYANOGBEZINA DANIEL
Generates HTML reports from security scan results
"""

import json
import os
from datetime import datetime
from pathlib import Path

class ReportGenerator:
    
    def __init__(self):
        self.report_data = {
            'scan_date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'project': 'SecurePipe Security Scan',
            'developer': 'OYANOGBEZINA DANIEL',
            'total_issues': 0,
            'critical': 0,
            'high': 0,
            'medium': 0,
            'low': 0,
            'findings': []
        }
    
    def load_scan_results(self):
        """Load results from all scanners"""
        report_dir = Path('reports')
        
        # Load secrets report
        secrets_file = report_dir / 'secrets-report.json'
        if secrets_file.exists():
            with open(secrets_file) as f:
                secrets_data = json.load(f)
                self.report_data['findings'].extend(secrets_data.get('findings', []))
        
        # Load Bandit report (will be created by GitHub Actions)
        bandit_file = report_dir / 'bandit-report.json'
        if bandit_file.exists():
            with open(bandit_file) as f:
                bandit_data = json.load(f)
                for result in bandit_data.get('results', []):
                    self.report_data['findings'].append({
                        'file': result['filename'],
                        'line': result['line_number'],
                        'type': result['test_name'],
                        'severity': result['issue_severity'],
                        'description': result['issue_text']
                    })
        
        # Load Safety report
        safety_file = report_dir / 'safety-report.json'
        if safety_file.exists():
            with open(safety_file) as f:
                safety_data = json.load(f)
                for vuln in safety_data:
                    self.report_data['findings'].append({
                        'file': 'requirements.txt',
                        'type': 'Vulnerable Dependency',
                        'severity': 'HIGH',
                        'description': f"{vuln[0]} {vuln[1]} has known vulnerability"
                    })
        
        # Calculate statistics
        for finding in self.report_data['findings']:
            severity = finding.get('severity', 'MEDIUM').upper()
            if severity == 'CRITICAL':
                self.report_data['critical'] += 1
            elif severity == 'HIGH':
                self.report_data['high'] += 1
            elif severity == 'MEDIUM':
                self.report_data['medium'] += 1
            else:
                self.report_data['low'] += 1
        
        self.report_data['total_issues'] = len(self.report_data['findings'])
    
    def generate_html(self):
        """Generate HTML report"""
        html = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SecurePipe Security Report</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 100%);
            color: #f8f9fa;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}
        
        header {{
            text-align: center;
            padding: 40px 20px;
            background: rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            margin-bottom: 30px;
            border: 2px solid #00d9ff;
        }}
        
        h1 {{
            color: #00d9ff;
            font-size: 36px;
            margin-bottom: 10px;
        }}
        
        .subtitle {{
            color: #6c757d;
            font-size: 18px;
        }}
        
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .stat-card {{
            background: rgba(255, 255, 255, 0.05);
            padding: 25px;
            border-radius: 12px;
            text-align: center;
            border: 2px solid rgba(0, 217, 255, 0.3);
        }}
        
        .stat-number {{
            font-size: 48px;
            font-weight: bold;
            margin-bottom: 10px;
        }}
        
        .stat-label {{
            color: #6c757d;
            font-size: 14px;
            text-transform: uppercase;
        }}
        
        .critical {{ color: #ff006e; border-color: #ff006e; }}
        .high {{ color: #fb5607; border-color: #fb5607; }}
        .medium {{ color: #ffbe0b; border-color: #ffbe0b; }}
        .low {{ color: #06ffa5; border-color: #06ffa5; }}
        
        .findings-section {{
            background: rgba(255, 255, 255, 0.05);
            padding: 30px;
            border-radius: 12px;
            border: 1px solid rgba(0, 217, 255, 0.2);
        }}
        
        h2 {{
            color: #00d9ff;
            margin-bottom: 20px;
            font-size: 28px;
        }}
        
        .finding {{
            background: rgba(255, 255, 255, 0.03);
            padding: 20px;
            margin-bottom: 15px;
            border-left: 4px solid #00d9ff;
            border-radius: 8px;
        }}
        
        .finding.critical {{ border-left-color: #ff006e; }}
        .finding.high {{ border-left-color: #fb5607; }}
        .finding.medium {{ border-left-color: #ffbe0b; }}
        .finding.low {{ border-left-color: #06ffa5; }}
        
        .finding-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 10px;
        }}
        
        .badge {{
            display: inline-block;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 12px;
            font-weight: 600;
            text-transform: uppercase;
        }}
        
        .badge.critical {{ background: rgba(255, 0, 110, 0.2); color: #ff006e; }}
        .badge.high {{ background: rgba(251, 86, 7, 0.2); color: #fb5607; }}
        .badge.medium {{ background: rgba(255, 190, 11, 0.2); color: #ffbe0b; }}
        .badge.low {{ background: rgba(6, 255, 165, 0.2); color: #06ffa5; }}
        
        .finding-file {{
            color: #00d9ff;
            font-family: monospace;
            font-size: 14px;
        }}
        
        .finding-description {{
            color: #f8f9fa;
            line-height: 1.6;
            margin-top: 10px;
        }}
        
        footer {{
            text-align: center;
            margin-top: 40px;
            padding: 20px;
            color: #6c757d;
            border-top: 2px solid rgba(0, 217, 255, 0.2);
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🛡️ SecurePipe Security Report</h1>
            <p class="subtitle">Developer: {self.report_data['developer']}</p>
            <p class="subtitle">Scan Date: {self.report_data['scan_date']}</p>
        </header>
        
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-number" style="color: #00d9ff;">{self.report_data['total_issues']}</div>
                <div class="stat-label">Total Issues</div>
            </div>
            <div class="stat-card critical">
                <div class="stat-number">{self.report_data['critical']}</div>
                <div class="stat-label">Critical</div>
            </div>
            <div class="stat-card high">
                <div class="stat-number">{self.report_data['high']}</div>
                <div class="stat-label">High</div>
            </div>
            <div class="stat-card medium">
                <div class="stat-number">{self.report_data['medium']}</div>
                <div class="stat-label">Medium</div>
            </div>
            <div class="stat-card low">
                <div class="stat-number">{self.report_data['low']}</div>
                <div class="stat-label">Low</div>
            </div>
        </div>
        
        <div class="findings-section">
            <h2>Security Findings</h2>
"""
        
        # Add findings
        for finding in self.report_data['findings']:
            severity = finding.get('severity', 'MEDIUM').lower()
            file_path = finding.get('file', 'Unknown')
            line = finding.get('line', '')
            issue_type = finding.get('type', 'Security Issue')
            description = finding.get('description', finding.get('match', 'No description available'))
            
            html += f"""
            <div class="finding {severity}">
                <div class="finding-header">
                    <span class="finding-file">{file_path}:{line}</span>
                    <span class="badge {severity}">{severity}</span>
                </div>
                <strong>{issue_type}</strong>
                <div class="finding-description">{description}</div>
            </div>
"""
        
        html += """
        </div>
        
        <footer>
            <p>Generated by SecurePipe - CI/CD Security Pipeline</p>
            <p>Project 7 - OYANOGBEZINA DANIEL</p>
        </footer>
    </div>
</body>
</html>
"""
        
        # Save report
        report_file = 'reports/security-report.html'
        os.makedirs('reports', exist_ok=True)
        with open(report_file, 'w') as f:
            f.write(html)
        
        print(f"\n📊 HTML Report generated: {report_file}")
        return report_file

def main():
    generator = ReportGenerator()
    generator.load_scan_results()
    generator.generate_html()

if __name__ == '__main__':
    main()
