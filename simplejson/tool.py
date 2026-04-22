r"""Command-line tool to validate and pretty-print JSON

Usage::

    $ echo '{"json":"obj"}' | python -m simplejson.tool
    {
        "json": "obj"
    }
    $ echo '{ 1.2:3.4}' | python -m simplejson.tool
    Expecting property name: line 1 column 2 (char 2)

"""
import sys
import simplejson as json


def _load_tool_defaults():
    """Load tool output defaults from project configuration when available."""
    defaults = {
        'indent': '    ',
        'sort_keys': True,
        'use_decimal': True,
    }
    try:
        from conf import TOOL_DEFAULTS
        defaults.update(TOOL_DEFAULTS)
    except ImportError:
        pass
    return defaults


def main():
    tool_cfg = _load_tool_defaults()
    if len(sys.argv) == 1:
        infile = sys.stdin
        outfile = sys.stdout
    elif len(sys.argv) == 2:
        infile = open(sys.argv[1], 'r')
        outfile = sys.stdout
    elif len(sys.argv) == 3:
        infile = open(sys.argv[1], 'r')
        outfile = open(sys.argv[2], 'w')
    else:
        raise SystemExit(sys.argv[0] + " [infile [outfile]]")
    with infile:
        try:
            obj = json.load(infile,
                            object_pairs_hook=json.OrderedDict,
                            use_decimal=tool_cfg.get('use_decimal', True))
        except ValueError:
            raise SystemExit(sys.exc_info()[1])
    with outfile:
        json.dump(obj, outfile,
                  sort_keys=tool_cfg.get('sort_keys', True),
                  indent=tool_cfg.get('indent', '    '),
                  use_decimal=tool_cfg.get('use_decimal', True))
        outfile.write('\n')


if __name__ == '__main__':
    main()
