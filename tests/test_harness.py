"""Local checks only. No live probes or network access."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / '.agents/skills'
sys.path.insert(0, str(SKILLS / 'server-discovery/scripts'))
import render_index as index
import render_map


class Inventory(unittest.TestCase):
    def test_settings(self):
        config = index.load_config(ROOT)
        self.assertFalse(config['password_in_card'])
        self.assertEqual(config['mirror'], 'box-path')
        self.assertEqual(config['map']['output'], 'network-map.html')
        self.assertFalse((ROOT / 'network-map.html').is_symlink())

    def test_cards(self):
        hosts = {}
        for site in ROOT.iterdir():
            if not site.is_dir() or site.name.startswith('.') or site.name in ('docs', 'tests'):
                continue
            self.assertFalse(site.is_symlink(), site)
            self.assertIn('namespace', index.read_meta(site / 'README.md') or {}, site)
            for host in site.iterdir():
                if not host.is_dir() or host.name.startswith('.'):
                    continue
                self.assertFalse(host.is_symlink(), host)
                card = index.read_meta(host / 'README.md') or {}
                self.assertIn('hostname', card, host)
                hosts[host.relative_to(ROOT).as_posix()] = card
                if site.name == 'rehearsal':
                    self.assertIsNone(card['ssh'])
                    self.assertEqual(card['status'], 'pending')
        for label in hosts:
            chain = set()
            while label is not None:
                self.assertNotIn(label, chain, 'SSH jump cycle')
                chain.add(label)
                self.assertIn(label, hosts)
                label = hosts[label]['jump']

    def test_topology(self):
        _, notes = render_map.build_graph(ROOT)
        self.assertEqual(notes, [])


class Agents(unittest.TestCase):
    def test_entrypoints(self):
        self.assertEqual((ROOT / 'CLAUDE.md').readlink(), Path('AGENTS.md'))
        lock = json.loads((ROOT / '.agents/skills.lock.json').read_text())
        self.assertEqual(set(lock), {d.name for d in SKILLS.iterdir() if d.is_dir()})
        for name, source in lock.items():
            skill = SKILLS / name
            meta = index.read_meta(skill / 'SKILL.md')
            self.assertEqual(meta['name'], name)
            self.assertEqual(meta['metadata']['version'], source['version'])
            self.assertFalse((skill / '.git').exists())
            for client in ('.cursor', '.claude', '.coddy'):
                alias = ROOT / client / 'skills' / name
                self.assertFalse(alias.readlink().is_absolute())
                self.assertTrue(alias.samefile(skill))

    def test_rule_mirrors(self):
        cursor = {p.stem: p for p in (ROOT / '.cursor/rules').glob('*.mdc')}
        claude = {p.stem: p for p in (ROOT / '.claude/rules').glob('*.md')}
        self.assertEqual(cursor.keys(), claude.keys())
        for name, path in cursor.items():
            data, body = index.split_frontmatter(path.read_text())
            text = claude[name].read_text()
            meta, other = index.split_frontmatter(text) if text.startswith('---\n') else ({}, text)
            self.assertEqual(body, other, name)
            globs = data.get('globs', [])
            self.assertEqual(meta.get('paths', []), [globs] if isinstance(globs, str) else globs, name)
            self.assertIs(data['alwaysApply'], not globs, name)

    def test_codex_hook(self):
        events = json.loads((ROOT / '.codex/hooks.json').read_text())['hooks']
        host = 'sample/machine/README.md'
        cases = [
            ('SessionStart', {}, '00-workflow'),
            ('apply_patch', f'*** Add File: {host}', '10-host-cards'),
            ('apply_patch', '*** Update File: sample/README.md', '20-topology'),
            ('apply_patch', f'*** Delete File: {host}', '10-host-cards'),
            ('apply_patch', f'*** Update File: old\n*** Move to: {host}', '10-host-cards'),
            ('Edit', {'file_path': 'sample/machine/etc/app.conf'}, '30-mirrors'),
            ('Write', {'file_path': 'fleet.yaml'}, '20-topology'),
            ('Write', {'file_path': 'docs/demo.md'}, None),
        ]
        with tempfile.TemporaryDirectory() as tmp:
            for i, (tool, data, expected) in enumerate(cases):
                event = 'SessionStart' if tool == 'SessionStart' else 'PreToolUse'
                payload = dict(hook_event_name=event, session_id=str(i), source='startup',
                               tool_name=tool, tool_input=data)
                self.assertRegex('startup' if event == 'SessionStart' else tool, events[event][0]['matcher'])
                output = subprocess.check_output(
                    [sys.executable, ROOT / '.codex/hooks/attach_rules.py'],
                    input=json.dumps(payload), text=True, env=dict(os.environ, TMPDIR=tmp))
                if expected:
                    context = json.loads(output)['hookSpecificOutput']['additionalContext']
                    self.assertIn(f'.cursor/rules/{expected}.mdc', context)
                else:
                    self.assertFalse(output)
