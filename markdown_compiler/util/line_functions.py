'''
Each function takes a single line and transforms it in some way.

Four functions are stubs -- they return their input unchanged and must
be implemented.  Five are already implemented and must not be touched.
'''


def _pair(line, delim, open_tag, close_tag):
    '''
    Replace each alternating pair of delim with open_tag/close_tag.

    >>> _pair('a*b*c', '*', '<i>', '</i>')
    'a<i>b</i>c'
    >>> _pair('a*b', '*', '<i>', '</i>')
    'a<i>b'
    '''
    out, i, opened = '', 0, False
    while i < len(line):
        if line[i:i + len(delim)] == delim:
            out += close_tag if opened else open_tag
            opened = not opened
            i += len(delim)
        else:
            out += line[i]
            i += 1
    return out


def compile_headers(line):
    import re
    return re.sub(r'^(#{1,6})\s+(.*)$', lambda m: f'<h{len(m.group(1))}> {m.group(2)}</h{len(m.group(1))}>', line)


def compile_italic_star(line):
    if line.count('*') % 2:
        return line
    return _pair(line, '*', '<i>', '</i>')


def compile_italic_underscore(line):
    return _pair(line, '_', '<i>', '</i>')


def compile_strikethrough(line):
    return _pair(line, '~~', '<ins>', '</ins>')


def compile_bold_stars(line):
    if line.count('**') % 2:
        return line
    return _pair(line, '**', '<b>', '</b>')


def compile_bold_underscore(line):
    if line.count('__') % 2:
        return line
    return _pair(line, '__', '<b>', '</b>')


def compile_code_inline(line):
    out, inside, i = '', False, 0
    while i < len(line):
        if line[i:i + 3] == '```':
            out += '```'
            i += 3
            continue
        c = line[i]
        if c == '`':
            out += '</code>' if inside else '<code>'
            inside = not inside
        elif inside and c == '<':
            out += '&lt;'
        elif inside and c == '>':
            out += '&gt;'
        else:
            out += c
        i += 1
    return out


def compile_links(line):
    out = line
    while '[' in out and '](' in out:
        i = out.find('[')
        j = out.find('](', i)
        k = out.find(')', j)
        if j < 0 or k < 0:
            break
        out = out[:i] + f'<a href="{out[j+2:k]}">{out[i+1:j]}</a>' + out[k+1:]
    return out


def compile_images(line):
    out = line
    while '![' in out and '](' in out:
        i = out.find('![')
        j = out.find('](', i)
        k = out.find(')', j)
        if j < 0 or k < 0:
            break
        out = out[:i] + f'<img src="{out[j+2:k]}" alt="{out[i+2:j]}" />' + out[k+1:]
    return out
