# 由 mindmap.md 產生 index.html
import html, pathlib
md = pathlib.Path('mindmap.md').read_text(encoding='utf-8')
tpl = pathlib.Path('template.html').read_text(encoding='utf-8')
pathlib.Path('index.html').write_text(tpl.replace('%%MD%%', md.replace('</script', '<\\/script')), encoding='utf-8')
