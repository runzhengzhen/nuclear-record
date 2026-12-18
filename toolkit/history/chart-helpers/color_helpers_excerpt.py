"""Pure original color helpers; project records, paths and automatic writes removed."""

def rgb(value):
    return [int(value[i:i+2], 16) for i in (1, 3, 5)]

def luminance(color):
    c = [v/255 for v in color]
    c = [v/12.92 if v <= 0.04045 else ((v+.055)/1.055)**2.4 for v in c]
    return sum(x*w for x,w in zip(c, (.2126, .7152, .0722)))
