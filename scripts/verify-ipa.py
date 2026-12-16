#!/usr/bin/env python3
"""Fail-closed layout and identity check for the DSH Go 2.0.0 test IPA."""
import argparse
import hashlib
import json
import pathlib
import plistlib
import struct
import zipfile

EXPECTED_VERSION = '2.0.0'
EXPECTED_BUILD = '20000002'
EXPECTED_BUNDLE = 'io.github.ccch1mneyyy.dshgo'


def arm64_text(binary):
    if binary[:4] == b'\xca\xfe\xba\xbe':
        count = struct.unpack_from('>I', binary, 4)[0]
        for i in range(count):
            cpu, _, start, size, _ = struct.unpack_from('>IIIII', binary, 8 + i * 20)
            if cpu == 0x0100000C:
                binary = binary[start:start + size]
                break
        else:
            raise ValueError('No ARM64 slice')
    if binary[:4] != b'\xcf\xfa\xed\xfe' or struct.unpack_from('<I', binary, 4)[0] != 0x0100000C:
        raise ValueError('Unexpected Mach-O architecture')
    ptr = 32
    text = None
    for _ in range(struct.unpack_from('<I', binary, 16)[0]):
        cmd, length = struct.unpack_from('<II', binary, ptr)
        if cmd == 0x19:
            for i in range(struct.unpack_from('<I', binary, ptr + 64)[0]):
                section, _, _, size, offset = struct.unpack_from('<16s16sQQI', binary, ptr + 72 + i * 80)
                if section.rstrip(b'\0') == b'__text' and size > 1024:
                    text = binary[offset:offset + size]
                    if len(text) != size:
                        raise ValueError('Truncated Mach-O section')
        ptr += length
    if text is None:
        raise ValueError('No ARM64 instruction section')
    return text


def inspect(ipa):
    with zipfile.ZipFile(ipa) as z:
        bad = z.testzip()
        if bad is not None:
            raise ValueError(f'IPA corrupt at {bad}')
        names = z.namelist()
        plist = plistlib.loads(z.read('Payload/Runner.app/Info.plist'))
        binary = z.read('Payload/Runner.app/Frameworks/App.framework/App')
        text = arm64_text(binary)
    extension_entries = [n for n in names if n.startswith('Payload/Runner.app/PlugIns/') or n.endswith('.appex')]
    provisioning = [n for n in names if n.endswith('embedded.mobileprovision')]
    return {
        'file': ipa.name,
        'bytes': ipa.stat().st_size,
        'ipa_sha256': hashlib.file_digest(ipa.open('rb'), 'sha256').hexdigest(),
        'version': plist.get('CFBundleShortVersionString'),
        'build': plist.get('CFBundleVersion'),
        'bundle': plist.get('CFBundleIdentifier'),
        'platform': plist.get('DTPlatformName'),
        'ipad': 2 in plist.get('UIDeviceFamily', []),
        'extension_entries': len(extension_entries),
        'provisioning_entries': len(provisioning),
        'dart_architecture': 'arm64',
        'dart_text_sha256': hashlib.sha256(text).hexdigest(),
        'dart_text_bytes': len(text),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('ipa', type=pathlib.Path)
    parser.add_argument('--baseline', type=pathlib.Path, help='optional older IPA; require a distinct Dart text hash')
    args = parser.parse_args()
    info = inspect(args.ipa)
    if (info['version'], info['build'], info['bundle']) != (EXPECTED_VERSION, EXPECTED_BUILD, EXPECTED_BUNDLE):
        raise ValueError(f'Incorrect IPA identity: {info}')
    if info['platform'] != 'iphoneos' or not info['ipad']:
        raise ValueError(f'Incorrect IPA platform metadata: {info}')
    if info['extension_entries'] or info['provisioning_entries']:
        raise ValueError(f'IPA is not a clean freesign layout: {info}')
    result = {'verified': info}
    if args.baseline:
        old = inspect(args.baseline)
        if old['dart_text_sha256'] == info['dart_text_sha256']:
            raise ValueError('Dart ARM64 instructions are identical to the baseline IPA')
        result['baseline_dart_text_sha256'] = old['dart_text_sha256']
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
