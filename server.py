#!/usr/bin/env python3
"""Story Garden - 小说创作系统 API 服务器"""

import json
import os
import re
from http.server import HTTPServer, SimpleHTTPRequestHandler

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = 8888


def parse_frontmatter(text):
    """解析 YAML frontmatter（简易解析器，不依赖 PyYAML）"""
    m = re.match(r'^---\s*\n(.*?)\n---\s*\n', text, re.DOTALL)
    if not m:
        return {}, text
    fm = {}
    for line in m.group(1).strip().split('\n'):
        line = line.strip()
        if ':' in line:
            key, _, val = line.partition(':')
            key = key.strip()
            val = val.strip()
            if val.startswith('"') and val.endswith('"'):
                val = val[1:-1]
            fm[key] = val
    body = text[m.end():]
    return fm, body


def parse_md_table(text):
    """解析 Markdown 表格为 list[dict]"""
    lines = [l.strip() for l in text.strip().split('\n') if l.strip()]
    if len(lines) < 3:
        return []
    # 找到表头
    header_line = None
    start = 0
    for i, l in enumerate(lines):
        if '|' in l and not l.startswith('|---'):
            header_line = l
            start = i
            break
    if not header_line:
        return []
    headers = [h.strip() for h in header_line.strip('|').split('|')]
    rows = []
    for l in lines[start + 2:]:  # skip header + separator
        if '|' not in l:
            break
        cells = [c.strip() for c in l.strip('|').split('|')]
        if len(cells) == len(headers):
            rows.append(dict(zip(headers, cells)))
    return rows


def parse_info_table(body):
    """解析 ## 基础信息 下的 | 字段 | 值 | 表格"""
    m = re.search(r'##\s*基础信息\s*\n(.*?)(?=\n##|\Z)', body, re.DOTALL)
    if not m:
        return {}
    return {row.get('字段', ''): row.get('值', '') for row in parse_md_table(m.group(1)) if row.get('字段')}


def parse_sections(body):
    """解析 markdown 为 {heading: content} 字典"""
    sections = {}
    current = None
    buf = []
    for line in body.split('\n'):
        hm = re.match(r'^(#{1,3})\s+(.+)', line)
        if hm:
            if current:
                sections[current] = '\n'.join(buf).strip()
            current = hm.group(2).strip()
            buf = []
        else:
            buf.append(line)
    if current:
        sections[current] = '\n'.join(buf).strip()
    return sections


def read_characters():
    """读取 wiki/人物/ 下所有人物卡"""
    char_dir = os.path.join(BASE_DIR, 'wiki', '人物')
    if not os.path.isdir(char_dir):
        return []
    chars = []
    for f in sorted(os.listdir(char_dir)):
        if not f.endswith('.md'):
            continue
        with open(os.path.join(char_dir, f), 'r', encoding='utf-8') as fh:
            text = fh.read()
        fm, body = parse_frontmatter(text)
        info = parse_info_table(body)
        sections = parse_sections(body)
        chars.append({
            'filename': f,
            'frontmatter': fm,
            'info': info,
            'sections': {k: v for k, v in sections.items() if k not in ('基础信息',)},
        })
    return chars


def read_config():
    """读取 raw/项目配置.md"""
    path = os.path.join(BASE_DIR, 'raw', '项目配置.md')
    if not os.path.isfile(path):
        return {}
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    config = {}
    current_section = None
    for line in text.split('\n'):
        sm = re.match(r'^##\s+(.+)', line)
        if sm:
            current_section = sm.group(1).strip()
            continue
        if current_section and '|' in line and '---' not in line and '参数' not in line:
            cells = [c.strip() for c in line.strip('|').split('|')]
            if len(cells) >= 2:
                config[cells[0]] = cells[1]
    return config


def read_status():
    """读取 wiki/生成状态.md"""
    path = os.path.join(BASE_DIR, 'wiki', '生成状态.md')
    if not os.path.isfile(path):
        return {}
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    result = {}
    current_section = None
    buf = []
    for line in text.split('\n'):
        sm = re.match(r'^##\s+(.+)', line)
        if sm:
            if current_section:
                result[current_section] = '\n'.join(buf).strip()
            current_section = sm.group(1).strip()
            buf = []
        else:
            buf.append(line)
    if current_section:
        result[current_section] = '\n'.join(buf).strip()
    # 解析各部分
    parsed = {}
    for key, val in result.items():
        if '卷号' in val:
            parsed[key] = parse_md_table(val)
        else:
            # key-value 列表
            items = {}
            for l in val.split('\n'):
                lm = re.match(r'^-\s+(.+?)：(.+)', l.strip())
                if lm:
                    items[lm.group(1).strip()] = lm.group(2).strip()
            parsed[key] = items if items else val
    return parsed


def read_networks():
    """读取 wiki/网络/ 下所有网络文件"""
    net_dir = os.path.join(BASE_DIR, 'wiki', '网络')
    if not os.path.isdir(net_dir):
        return []
    nets = []
    for f in sorted(os.listdir(net_dir)):
        if not f.endswith('.md'):
            continue
        with open(os.path.join(net_dir, f), 'r', encoding='utf-8') as fh:
            text = fh.read()
        fm, body = parse_frontmatter(text)
        nets.append({
            'filename': f,
            'frontmatter': fm,
            'body': body.strip(),
        })
    return nets


def read_skills():
    """读取 reference_library/skills/ 下所有技能卡"""
    skill_dir = os.path.join(BASE_DIR, 'reference_library', 'skills')
    if not os.path.isdir(skill_dir):
        return []
    skills = []
    for f in sorted(os.listdir(skill_dir)):
        if not f.endswith('.md'):
            continue
        with open(os.path.join(skill_dir, f), 'r', encoding='utf-8') as fh:
            text = fh.read()
        fm, _ = parse_frontmatter(text)
        skills.append({
            'filename': f,
            'skill_id': fm.get('skill_id', ''),
            'name': fm.get('name', ''),
            'type': fm.get('type', ''),
            'trigger': fm.get('trigger', ''),
        })
    return skills


def read_dir_cards(subdir, card_type=None):
    """通用：读取 wiki/子目录/ 下所有卡片"""
    d = os.path.join(BASE_DIR, 'wiki', subdir)
    if not os.path.isdir(d):
        return []
    cards = []
    for f in sorted(os.listdir(d)):
        if not f.endswith('.md'):
            continue
        with open(os.path.join(d, f), 'r', encoding='utf-8') as fh:
            text = fh.read()
        fm, body = parse_frontmatter(text)
        if card_type and fm.get('type') != card_type:
            continue
        cards.append({
            'filename': f,
            'frontmatter': fm,
            'body': body.strip()[:500],  # 截断避免过大
        })
    return cards


def read_blueprint_info():
    """读取全景图.md 的基础信息段"""
    path = os.path.join(BASE_DIR, 'wiki', '书级总纲', '全景图.md')
    if not os.path.isfile(path):
        return {}
    with open(path, 'r', encoding='utf-8') as f:
        text = f.read()
    m = re.search(r'##\s*基础信息\s*\n(.*?)(?=\n##|\Z)', text, re.DOTALL)
    if not m:
        return {}
    return {row.get('字段', ''): row.get('值', '') for row in parse_md_table(m.group(1)) if row.get('字段')}


# API 路由表
API_ROUTES = {
    '/api/config': lambda: read_config(),
    '/api/status': lambda: read_status(),
    '/api/characters': lambda: read_characters(),
    '/api/networks': lambda: read_networks(),
    '/api/skills': lambda: read_skills(),
    '/api/volumes': lambda: read_dir_cards('卷宗', 'volume_summary'),
    '/api/chapters': lambda: read_dir_cards('章节', 'chapter'),
    '/api/scenes': lambda: read_dir_cards('情节', 'scene'),
    '/api/blueprint': lambda: read_blueprint_info(),
}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def do_GET(self):
        # API 路由
        if self.path in API_ROUTES:
            data = API_ROUTES[self.path]()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(data, ensure_ascii=False, indent=2).encode('utf-8'))
            return
        # 根路径 -> index.html
        if self.path == '/':
            self.path = '/index.html'
        # 默认静态文件
        super().do_GET()

    def log_message(self, format, *args):
        pass  # 静默日志


if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0', PORT), Handler)
    print(f'Story Garden API 服务器已启动: http://localhost:{PORT}')
    print(f'数据目录: {BASE_DIR}')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\n服务器已停止')
        server.server_close()
