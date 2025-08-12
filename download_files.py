#!/usr/bin/env python3
"""
Script to collect all project files for deployment
"""
import os
import shutil
from datetime import datetime

def create_deployment_package():
    """Create a deployment package with all necessary files"""
    
    # Create deployment directory
    deploy_dir = f"hostel_management_deploy_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    os.makedirs(deploy_dir, exist_ok=True)
    
    # Backend files to copy
    backend_files = [
        'main.py',
        'app.py', 
        'models.py',
        'routes.py',
        'render_requirements.txt',
        'render.yaml',
        'README.md',
        'DEPLOYMENT_GUIDE.md'
    ]
    
    # Copy backend files
    for file in backend_files:
        if os.path.exists(file):
            shutil.copy2(file, deploy_dir)
            print(f"✓ Copied {file}")
        else:
            print(f"✗ Missing {file}")
    
    # Copy templates directory
    if os.path.exists('templates'):
        shutil.copytree('templates', os.path.join(deploy_dir, 'templates'))
        print("✓ Copied templates/ directory")
    
    print(f"\n🎉 Deployment package created in: {deploy_dir}/")
    print("\nNext steps:")
    print("1. Upload these files to a GitHub repository")
    print("2. Connect the repo to Render")
    print("3. Follow the DEPLOYMENT_GUIDE.md instructions")

if __name__ == "__main__":
    create_deployment_package()