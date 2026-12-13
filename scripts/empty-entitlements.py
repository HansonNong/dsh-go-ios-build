import pathlib
import sys
BASE = pathlib.Path('app/ios')
PLIST = '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n<plist version="1.0">\n<dict/>\n</plist>\n'
FILES = [
    'Runner/Runner.entitlements',
    'ShareExtension/ShareExtension.entitlements',
    'CompanionWidget/CompanionWidget.entitlements',
    'PhoneRunner/PhoneRunner.entitlements',
    'PhoneRunner/PhoneRunnerSelf.entitlements',
]
for rel in FILES:
    p = BASE / rel
    if p.exists():
        p.write_text(PLIST)
        print('emptied', p)
    else:
        print('missing', p, file=sys.stderr)
