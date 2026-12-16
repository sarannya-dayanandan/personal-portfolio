"""Hydrate pinned supporting files without running upstream programs."""
import argparse, hashlib, json, shutil, subprocess, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def git(folder, *args):
    return subprocess.check_output(['git', *args], cwd=folder, text=True).strip()
def restore(item, dest):
    with tempfile.TemporaryDirectory() as temp:
        repo = item['repository']
        rev = item['revision']
        git(temp, 'init', '-q')
        git(temp, 'fetch', '--depth=1', '--filter=blob:none', 'https://github.com/'+repo+'.git', rev)
        if git(temp,'rev-parse','FETCH_HEAD') != rev:
            raise RuntimeError('Unexpected revision')
        git(temp,'checkout','FETCH_HEAD','--',item['path'])
        source = Path(temp)/item['path']
        for file in source.rglob('*'):
            if file.is_symlink():
                raise RuntimeError('Unexpected symbolic link')
        if (source/'SKILL.md').read_bytes() != (dest/'SKILL.md').read_bytes():
            raise RuntimeError('Entry differs from locked source')
        files = [f for f in source.rglob('*') if f.is_file()]
        if len(files) != item['files']:
            raise RuntimeError('Incomplete source')
        for file in files:
            to = dest/file.relative_to(source)
            if to.exists() and to.read_bytes()!=file.read_bytes():
                raise RuntimeError(f'Refusing to overwrite {to}')
        for file in files:
            to = dest/file.relative_to(source)
            if not to.exists():
                to.parent.mkdir(parents=True,exist_ok=True)
                shutil.copy2(file,to)
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--install',action='store_true')
    parser.add_argument('--entries-only',action='store_true')
    args=parser.parse_args()
    missing=[]
    for item in json.loads((ROOT/'skills.lock.json').read_text()):
        dest = ROOT/'.agents'/'skills'/item['name']
        data = (dest/'SKILL.md').read_bytes()
        if hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()!=item['entry']:
            raise RuntimeError('Modified entry '+item['name'])
        if args.install and item['files']>1:
            restore(item,dest)
        count=sum(1 for f in dest.rglob('*') if f.is_file() and f!=dest/'LICENSE')
        print(item['name'], 'entry verified, files', count, '/', item['files'])
        if count<item['files']: missing.append(item['name'])
    if missing and not args.entries_only:
        raise SystemExit('Run python3 scripts/skills.py --install to restore supporting files.')
if __name__ == '__main__': main()
