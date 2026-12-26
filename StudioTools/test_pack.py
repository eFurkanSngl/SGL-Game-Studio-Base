import tempfile, runpy, sys, pathlib, subprocess, json
from unittest.mock import patch
m=runpy.run_path(str(pathlib.Path(__file__).with_name('pack.py')))['main'].__globals__
with tempfile.TemporaryDirectory() as tmp:
    home=pathlib.Path(tmp)
    m['HOME']=home
    def fake(repo):
        d=home/'repos'/repo
        if d.exists(): return d
        d.mkdir(parents=True)
        for owner,rel in m['SOURCES']:
            if owner==repo:
                (d/rel).mkdir(parents=True)
                (d/rel/'SKILL.md').write_text('test')
        def git(*a): return subprocess.check_output(['git','-C',str(d),*a],text=True).strip()
        git('init','-q')
        git('add','.')
        git('-c','user.name=Test','-c','user.email=test@example.invalid','commit','-qm','test','--allow-empty')
        m['PINS'][repo]=git('rev-parse','HEAD')
        return d
    m['acquire']=fake
    for x in range(2):
        with patch.object(sys,'argv',['pack','--pack','all']):m['main']()
    assert len(list((home/'skills').glob('*/SKILL.md')))==18
    p=home/'testgame'
    for folder in ['ProjectSettings','Packages','Assets']:(p/folder).mkdir(parents=True)
    settings=p/'ProjectSettings/ProjectSettings.asset'
    settings.write_text('productName: Other')
    (p/'ProjectSettings/ProjectVersion.txt').write_text('m_EditorVersion: 2022.3.10f1')
    target=p/'Packages/manifest.json'
    original='{"dependencies":{"existing":"1"}}'
    target.write_text(original)
    try:m['rive'](p)
    except ValueError:pass
    else:raise AssertionError()
    assert target.read_text()==original
    settings.write_text('productName: Tile Clubs')
    m['rive'](p)
    m['rive'](p)
    assert next(target.parent.glob('*.bak')).read_text()==original
    assert json.loads(target.read_text())['dependencies']['existing']=='1'
    settings.write_text("productName: TileMatch")
    try:m['rive'](p)
    except ValueError:pass
    else:raise AssertionError()
    alias=home/"Tile Clubs 2"
    p.rename(alias)
    (alias/'Packages/manifest.json').write_text(original)
    m['rive'](alias)
    assert m['RIVE'] in (alias/'Packages/manifest.json').read_text()
    changed=home/'skills/sgl-web-app/SKILL.md'
    changed.write_text('private')
    with patch.object(sys,'argv',['pack']):
        try:m['main']()
        except SystemExit:pass
        else:raise AssertionError()
    assert changed.read_text()=='private'
    print('PASS 18 targets, repeated install, backup, unrelated game, existing edit')
