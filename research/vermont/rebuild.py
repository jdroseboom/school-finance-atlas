"""Rebuild FY 2027 homestead rates from district spending (packet D1, D6; Act 169; Act 84). Run: python3 -I rebuild.py"""
YIELD, NONHOME, SA, LIMIT = 9401, 1.643, .7033, 16470
# town: spending per weighted pupil, CLA, FY25 discount in cents, published district and homestead rates
T = {'Burlington': (15787.02, .7625, 0, 1.6793, 1.5489), 'Winooski': (14896.28, .9637, 0, 1.5845, 1.1563),
     'Georgia': (15719.92, .5888, 13, 1.5612, 1.8648), 'Stratton': (11623.83, .8323, 14, 1.1174, .9442)}
for t, (s, cla, cents, pd, ph) in T.items():
    excess = max(0, s - LIMIT)
    d = round((s + excess) / YIELD - round(cents / 100 * .6 / SA, 3), 4)
    h = round(pd / round(cla / SA, 4), 4)
    print(t, 'district', d, pd, 'homestead', h, ph)
    assert abs(d - pd) <= .0002 and abs(h - ph) <= .0001
for t, cla, ph in (('Woodstock', .5257, 2.6907), ('Killington', 1, 1.4145), ('Plymouth', .4544, 3.1130), ('Bridgewater', 1.0086, 1.4025)):
    assert abs(2.0113 / round(cla / SA, 4) - ph) <= .0002, t
s = 16571.25; assert round((s + s - LIMIT) / YIELD, 4) == 1.7735   # Jay, clean excess case
print('Mountain Views, spending alone', round(18055.89 / YIELD, 4), 'published 2.0113; all excess counted', round((2*18055.89 - LIMIT) / YIELD, 4))
print('Burlington spending', round(15787.02 * 6909.4))
