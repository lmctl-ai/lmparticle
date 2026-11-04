"""Run visual-example physics and file handoffs without rendering hosts."""
import re, subprocess, tempfile
from pathlib import Path
from invocation import compiler_cmd

root = Path.cwd()
sources = sorted((root / 'examples/visual').glob('*.lms'))
assert len(sources) == 19, len(sources)
handoffs = 0
with tempfile.TemporaryDirectory(prefix='visual-data-', dir=root / 'build') as directory:
    for source in sources:
        text = source.read_text()
        assert 'r.stdout' not in text, source
        renderer = re.search(r'^\s*\w+\s*=\s*_lmcode_ cli="(?:lmplot|lmcad|lmdraw)"', text, re.M)
        assert renderer, source
        prefix = text[:renderer.start()].replace(' install="github:lmctl-ai/lmparticle@latest"', '')
        scratch = Path(directory) / source.stem
        scratch.mkdir()
        program = scratch / source.name
        program.write_text(prefix)
        result = subprocess.run(compiler_cmd() + [str(program)], cwd=scratch,
                                capture_output=True, text=True, timeout=300)
        assert result.returncode == 0, (source.name, result.stdout, result.stderr)
        for output in re.findall(r'output = read_file\("([^"]+)"\);', prefix):
            assert (scratch / output).stat().st_size > 0, source
            handoffs += 1
assert handoffs == 2, handoffs
print('PASS 19 offline visual physics programs and 2 explicit file handoffs')
