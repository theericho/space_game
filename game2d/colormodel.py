"""
Minimal color classes for 2D game support.
"""
import colorsys

# Standard X11 / CSS color names mapped to '#rrggbb'.  Covers the names this
# game uses ('red', 'blue', 'black') plus the common standard set.
_TK_COLORS = {
    'aliceblue': '#f0f8ff', 'antiquewhite': '#faebd7', 'aqua': '#00ffff',
    'aquamarine': '#7fffd4', 'azure': '#f0ffff', 'beige': '#f5f5dc',
    'bisque': '#ffe4c4', 'black': '#000000', 'blanchedalmond': '#ffebcd',
    'blue': '#0000ff', 'blueviolet': '#8a2be2', 'brown': '#a52a2a',
    'burlywood': '#deb887', 'cadetblue': '#5f9ea0', 'chartreuse': '#7fff00',
    'chocolate': '#d2691e', 'coral': '#ff7f50', 'cornflowerblue': '#6495ed',
    'cornsilk': '#fff8dc', 'crimson': '#dc143c', 'cyan': '#00ffff',
    'darkblue': '#00008b', 'darkcyan': '#008b8b', 'darkgoldenrod': '#b8860b',
    'darkgray': '#a9a9a9', 'darkgrey': '#a9a9a9', 'darkgreen': '#006400',
    'darkkhaki': '#bdb76b', 'darkmagenta': '#8b008b', 'darkolivegreen': '#556b2f',
    'darkorange': '#ff8c00', 'darkorchid': '#9932cc', 'darkred': '#8b0000',
    'darksalmon': '#e9967a', 'darkseagreen': '#8fbc8f', 'darkslateblue': '#483d8b',
    'darkslategray': '#2f4f4f', 'darkslategrey': '#2f4f4f', 'darkturquoise': '#00ced1',
    'darkviolet': '#9400d3', 'deeppink': '#ff1493', 'deepskyblue': '#00bfff',
    'dimgray': '#696969', 'dimgrey': '#696969', 'dodgerblue': '#1e90ff',
    'firebrick': '#b22222', 'floralwhite': '#fffaf0', 'forestgreen': '#228b22',
    'fuchsia': '#ff00ff', 'gainsboro': '#dcdcdc', 'ghostwhite': '#f8f8ff',
    'gold': '#ffd700', 'goldenrod': '#daa520', 'gray': '#808080', 'grey': '#808080',
    'green': '#008000', 'greenyellow': '#adff2f', 'honeydew': '#f0fff0',
    'hotpink': '#ff69b4', 'indianred': '#cd5c5c', 'indigo': '#4b0082',
    'ivory': '#fffff0', 'khaki': '#f0e68c', 'lavender': '#e6e6fa',
    'lavenderblush': '#fff0f5', 'lawngreen': '#7cfc00', 'lemonchiffon': '#fffacd',
    'lightblue': '#add8e6', 'lightcoral': '#f08080', 'lightcyan': '#e0ffff',
    'lightgoldenrodyellow': '#fafad2', 'lightgray': '#d3d3d3', 'lightgrey': '#d3d3d3',
    'lightgreen': '#90ee90', 'lightpink': '#ffb6c1', 'lightsalmon': '#ffa07a',
    'lightseagreen': '#20b2aa', 'lightskyblue': '#87cefa', 'lightslategray': '#778899',
    'lightslategrey': '#778899', 'lightsteelblue': '#b0c4de', 'lightyellow': '#ffffe0',
    'lime': '#00ff00', 'limegreen': '#32cd32', 'linen': '#faf0e6',
    'magenta': '#ff00ff', 'maroon': '#800000', 'mediumaquamarine': '#66cdaa',
    'mediumblue': '#0000cd', 'mediumorchid': '#ba55d3', 'mediumpurple': '#9370db',
    'mediumseagreen': '#3cb371', 'mediumslateblue': '#7b68ee',
    'mediumspringgreen': '#00fa9a', 'mediumturquoise': '#48d1cc',
    'mediumvioletred': '#c71585', 'midnightblue': '#191970', 'mintcream': '#f5fffa',
    'mistyrose': '#ffe4e1', 'moccasin': '#ffe4b5', 'navajowhite': '#ffdead',
    'navy': '#000080', 'oldlace': '#fdf5e6', 'olive': '#808000',
    'olivedrab': '#6b8e23', 'orange': '#ffa500', 'orangered': '#ff4500',
    'orchid': '#da70d6', 'palegoldenrod': '#eee8aa', 'palegreen': '#98fb98',
    'paleturquoise': '#afeeee', 'palevioletred': '#db7093', 'papayawhip': '#ffefd5',
    'peachpuff': '#ffdab9', 'peru': '#cd853f', 'pink': '#ffc0cb', 'plum': '#dda0dd',
    'powderblue': '#b0e0e6', 'purple': '#800080', 'rebeccapurple': '#663399',
    'red': '#ff0000', 'rosybrown': '#bc8f8f', 'royalblue': '#4169e1',
    'saddlebrown': '#8b4513', 'salmon': '#fa8072', 'sandybrown': '#f4a460',
    'seagreen': '#2e8b57', 'seashell': '#fff5ee', 'sienna': '#a0522d',
    'silver': '#c0c0c0', 'skyblue': '#87ceeb', 'slateblue': '#6a5acd',
    'slategray': '#708090', 'slategrey': '#708090', 'snow': '#fffafa',
    'springgreen': '#00ff7f', 'steelblue': '#4682b4', 'tan': '#d2b48c',
    'teal': '#008080', 'thistle': '#d8bfd8', 'tomato': '#ff6347',
    'turquoise': '#40e0d0', 'violet': '#ee82ee', 'wheat': '#f5deb3',
    'white': '#ffffff', 'whitesmoke': '#f5f5f5', 'yellow': '#ffff00',
    'yellowgreen': '#9acd32',
}


class RGB(object):
    """
    An RGBA color, with each channel an integer in 0..255.
    """

    def __init__(self, red, green, blue, alpha=255):
        self.red = int(red)
        self.green = int(green)
        self.blue = int(blue)
        self.alpha = int(alpha)

    def glColor(self):
        """Returns this color as a list ``[r, g, b, a]`` of floats in 0..1."""
        return [self.red / 255.0, self.green / 255.0,
                self.blue / 255.0, self.alpha / 255.0]

    @classmethod
    def CreateWebColor(cls, web):
        """Creates an RGB from a web string such as ``'#ff00ff'`` or ``'#ff00ffff'``."""
        text = web[1:] if web.startswith('#') else web
        red = int(text[0:2], 16)
        green = int(text[2:4], 16)
        blue = int(text[4:6], 16)
        alpha = int(text[6:8], 16) if len(text) >= 8 else 255
        return cls(red, green, blue, alpha)

    @classmethod
    def CreateName(cls, name):
        """Creates an RGB from a standard color name such as ``'red'``."""
        web = _TK_COLORS[name.lower()]
        return cls.CreateWebColor(web)

    def __repr__(self):
        return 'RGB(%d, %d, %d, %d)' % (self.red, self.green, self.blue, self.alpha)


class HSV(object):
    """
    An HSV color: hue in 0..360, saturation and value in 0..1.
    """

    def __init__(self, hue, saturation, value, alpha=1.0):
        self.hue = float(hue)
        self.saturation = float(saturation)
        self.value = float(value)
        self.alpha = float(alpha)

    def glColor(self):
        """Returns this color as a list ``[r, g, b, a]`` of floats in 0..1."""
        r, g, b = colorsys.hsv_to_rgb(self.hue / 360.0, self.saturation, self.value)
        return [r, g, b, self.alpha]

    def __repr__(self):
        return 'HSV(%s, %s, %s)' % (self.hue, self.saturation, self.value)


def is_webcolor(data):
    """Returns True if ``data`` is a web color string like ``'#rrggbb'``."""
    if not isinstance(data, str) or not data.startswith('#'):
        return False
    text = data[1:]
    if len(text) not in (6, 8):
        return False
    try:
        int(text, 16)
        return True
    except ValueError:
        return False


def is_tkcolor(data):
    """Returns True if ``data`` is a recognized standard color name."""
    return isinstance(data, str) and data.lower() in _TK_COLORS
